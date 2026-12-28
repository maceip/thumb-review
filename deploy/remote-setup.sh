#!/usr/bin/env bash
# Installs or updates Thumb review on this server. Run as root with FQDN set; /opt/thumb-review must hold the repo.
# Started by install.sh, by digitalocean.sh over SSH, or from a new droplet's user data (IN_CLOUD_INIT=1).
# Safe on a machine that already serves other sites: it reuses the Node and Caddy that are there,
# adds one Caddy site file, checks the whole config before reloading, and backs out if the check fails.
set -euo pipefail
: "${FQDN:?set FQDN to the host name of the site}"
die() { echo "error: $*" >&2; exit 1; }
[ "$(id -u)" = 0 ] || die "run as root"
[ -f /opt/thumb-review/server.js ] || die "/opt/thumb-review is missing; use deploy/install.sh"
export DEBIAN_FRONTEND=noninteractive
# On a first boot this script can be started by cloud-init itself; waiting for cloud-init then would never end.
[ -n "${IN_CLOUD_INIT:-}" ] || cloud-init status --wait >/dev/null 2>&1 || true

UPDATED=""
apt_install() {
  [ -n "$UPDATED" ] || { apt-get -o DPkg::Lock::Timeout=600 -y -qq update; UPDATED=1; }
  apt-get -o DPkg::Lock::Timeout=600 -y -qq install "$@" >/dev/null
}
listening() { [ -n "$(ss -ltnH "sport = :$1" 2>/dev/null)" ]; }
node_ok() { [ -x "$1" ] && "$1" -e 'process.exit(Number(process.versions.node.split(".")[0]) >= 18 ? 0 : 1)' 2>/dev/null; }

# Node 18+: keep the one that is here if a service user can run it.
NODE=""
for n in /usr/bin/node /usr/local/bin/node; do if node_ok "$n"; then NODE="$n"; break; fi; done
if [ -z "$NODE" ]; then apt_install nodejs; NODE=/usr/bin/node; node_ok "$NODE" || die "Node 18 or later is needed"; fi
command -v openssl >/dev/null || apt_install openssl
command -v curl >/dev/null || apt_install curl

# Web server: reuse a running Caddy, install Caddy on an empty machine, leave anything else alone.
CADDY_MAIN="${CADDY_MAIN:-}"
if command -v caddy >/dev/null && systemctl is-active -q caddy; then
  WEB=caddy
  [ -n "$CADDY_MAIN" ] || CADDY_MAIN="$(systemctl show caddy -p ExecStart --value | grep -o -- '--config [^ ;]*' | head -1 | cut -d' ' -f2 || true)"
elif listening 80; then WEB=other
else apt_install caddy; WEB=caddy; fi
CADDY_MAIN="${CADDY_MAIN:-/etc/caddy/Caddyfile}"

ENVF=/etc/thumb-review.env
PORT="$(sed -n 's/^PORT=//p' "$ENVF" 2>/dev/null | head -1 || true)"
if [ -z "$PORT" ]; then
  for p in $(seq 8787 8807); do if ! listening "$p"; then PORT="$p"; break; fi; done
fi
[ -n "$PORT" ] || die "no free port between 8787 and 8807"

id review >/dev/null 2>&1 || useradd --system --home-dir /var/lib/thumb-review --shell /usr/sbin/nologin review
install -d -o review -g review -m 750 /var/lib/thumb-review
chown -R root:root /opt/thumb-review

umask 077
[ -f "$ENVF" ] || printf 'REVIEW_KEY=%s\nAGENT_KEY=%s\n' "$(openssl rand -hex 16)" "$(openssl rand -hex 24)" > "$ENVF"
if [ -n "${NOTIFY:-}" ]; then DROP='^(PORT|HOST|DATA_DIR|PUBLIC_URL|NOTIFY_WEBHOOK)='; else DROP='^(PORT|HOST|DATA_DIR|PUBLIC_URL)='; fi
{ grep -v -E "$DROP" "$ENVF" || true; printf 'PORT=%s\nHOST=127.0.0.1\nDATA_DIR=/var/lib/thumb-review\nPUBLIC_URL=https://%s\n' "$PORT" "$FQDN"; [ -z "${NOTIFY:-}" ] || printf 'NOTIFY_WEBHOOK=%s\n' "$NOTIFY"; } > "$ENVF.new"
mv "$ENVF.new" "$ENVF"; chmod 600 "$ENVF"
umask 022

cat > /etc/systemd/system/thumb-review.service <<UNIT
[Unit]
Description=Thumb review
After=network-online.target
Wants=network-online.target

[Service]
User=review
EnvironmentFile=/etc/thumb-review.env
WorkingDirectory=/opt/thumb-review
ExecStart=$NODE /opt/thumb-review/server.js
Restart=always
RestartSec=2
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
PrivateTmp=true
ReadWritePaths=/var/lib/thumb-review

[Install]
WantedBy=multi-user.target
UNIT
# A daily copy of the comments, kept for 30 days.
cat > /etc/cron.daily/thumb-review <<'CRON'
#!/bin/sh
[ -f /var/lib/thumb-review/comments.json ] || exit 0
install -d -m 700 /var/backups/thumb-review
cp -p /var/lib/thumb-review/comments.json "/var/backups/thumb-review/comments-$(date +%F).json"
find /var/backups/thumb-review -name 'comments-*.json' -mtime +30 -delete
CRON
chmod 755 /etc/cron.daily/thumb-review

systemctl daemon-reload
systemctl enable -q thumb-review
systemctl restart thumb-review
sleep 1
curl -fsS -m 5 "http://127.0.0.1:$PORT/healthz" >/dev/null || die "the service did not start: journalctl -u thumb-review"

if [ "$WEB" = caddy ]; then
  SITE="$(dirname "$CADDY_MAIN")/thumb-review.caddy"
  case "$CADDY_MAIN" in *.json) die "Caddy here runs from JSON config ($CADDY_MAIN); proxy $FQDN to 127.0.0.1:$PORT in it by hand" ;; esac
  printf '%s {\n\tencode gzip\n\treverse_proxy 127.0.0.1:%s\n}\n' "$FQDN" "$PORT" > "$SITE"
  ADDED=""
  [ -f "$CADDY_MAIN" ] || : > "$CADDY_MAIN"
  if ! grep -q -F "import $SITE" "$CADDY_MAIN"; then cp -p "$CADDY_MAIN" "$CADDY_MAIN.before-thumb-review"; printf '\nimport %s\n' "$SITE" >> "$CADDY_MAIN"; ADDED=1; fi
  if ! caddy validate --config "$CADDY_MAIN" --adapter caddyfile >/tmp/thumb-review-caddy.log 2>&1; then
    [ -z "$ADDED" ] || cp -p "$CADDY_MAIN.before-thumb-review" "$CADDY_MAIN"
    rm -f "$SITE"; tail -5 /tmp/thumb-review-caddy.log >&2
    die "Caddy refused the new site, so its config was put back as it was. The app is running on 127.0.0.1:$PORT."
  fi
  systemctl enable -q caddy 2>/dev/null || true
  systemctl reload caddy 2>/dev/null || systemctl restart caddy
else
  echo "Another web server owns port 80 here, so its config was left alone. Proxy $FQDN to 127.0.0.1:$PORT in it."
fi

# The two links, kept on the server for whoever set it up.
RK="$(sed -n 's/^REVIEW_KEY=//p' "$ENVF" | head -1)"; AK="$(sed -n 's/^AGENT_KEY=//p' "$ENVF" | head -1)"
( umask 077; printf 'Reviewers:  https://%s/?k=%s\nAgent:      https://%s/inbox?a=%s\n' "$FQDN" "$RK" "$FQDN" "$AK" > /root/thumb-review-links.txt )
cat /root/thumb-review-links.txt
