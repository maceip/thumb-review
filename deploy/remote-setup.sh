#!/usr/bin/env bash
# Runs on the server as root: fed over SSH by digitalocean.sh, or run from a droplet's user data
# (IN_CLOUD_INIT=1, after cloning this repo to /opt/thumb-review). Needs FQDN; NOTIFY is optional.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
# On a first boot this script can be started by cloud-init itself; waiting for cloud-init then would never end.
[ -n "${IN_CLOUD_INIT:-}" ] || cloud-init status --wait >/dev/null 2>&1 || true

# Leave a web server that is already there alone.
FOREIGN=""
if ss -ltnpH 'sport = :80' 2>/dev/null | grep -q . && ! ss -ltnpH 'sport = :80' 2>/dev/null | grep -q caddy; then FOREIGN=1; fi

APT=(apt-get -o DPkg::Lock::Timeout=600 -y -qq)
"${APT[@]}" update
"${APT[@]}" install nodejs openssl curl >/dev/null
[ -n "$FOREIGN" ] || "${APT[@]}" install caddy >/dev/null
node -e 'process.exit(Number(process.versions.node.split(".")[0]) >= 18 ? 0 : 1)' || { echo "Node 18 or later is needed on the server" >&2; exit 1; }

id review >/dev/null 2>&1 || useradd --system --home-dir /var/lib/thumb-review --shell /usr/sbin/nologin review
install -d -o review -g review -m 750 /var/lib/thumb-review
chown -R root:root /opt/thumb-review

ENVF=/etc/thumb-review.env
umask 077
[ -f "$ENVF" ] || printf 'REVIEW_KEY=%s\nAGENT_KEY=%s\n' "$(openssl rand -hex 16)" "$(openssl rand -hex 24)" > "$ENVF"
if [ -n "${NOTIFY:-}" ]; then DROP='^(PORT|DATA_DIR|PUBLIC_URL|NOTIFY_WEBHOOK)='; else DROP='^(PORT|DATA_DIR|PUBLIC_URL)='; fi
{ grep -v -E "$DROP" "$ENVF" || true; printf 'PORT=8787\nDATA_DIR=/var/lib/thumb-review\nPUBLIC_URL=https://%s\n' "$FQDN"; [ -z "${NOTIFY:-}" ] || printf 'NOTIFY_WEBHOOK=%s\n' "$NOTIFY"; } > "$ENVF.new"
mv "$ENVF.new" "$ENVF"; chmod 600 "$ENVF"
umask 022

cat > /etc/systemd/system/thumb-review.service <<'UNIT'
[Unit]
Description=Thumb review
After=network-online.target
Wants=network-online.target

[Service]
User=review
EnvironmentFile=/etc/thumb-review.env
WorkingDirectory=/opt/thumb-review
ExecStart=/usr/bin/node /opt/thumb-review/server.js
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
systemctl daemon-reload
systemctl enable -q thumb-review
systemctl restart thumb-review

if [ -n "$FOREIGN" ]; then
  echo "Another web server already owns port 80 here, so its config was left alone. Proxy $FQDN to 127.0.0.1:8787 in it."
else
  printf '%s {\n\tencode gzip\n\treverse_proxy 127.0.0.1:8787\n}\n' "$FQDN" > /etc/caddy/thumb-review.caddy
  MAIN=/etc/caddy/Caddyfile
  if [ ! -f "$MAIN" ] || grep -q '/usr/share/caddy' "$MAIN"; then echo 'import /etc/caddy/thumb-review.caddy' > "$MAIN"
  elif ! grep -q 'thumb-review.caddy' "$MAIN"; then echo 'import /etc/caddy/thumb-review.caddy' >> "$MAIN"; fi
  systemctl enable -q caddy
  systemctl reload caddy 2>/dev/null || systemctl restart caddy
fi

sleep 1
curl -fsS -m 5 http://127.0.0.1:8787/healthz >/dev/null || { echo "The service did not start: journalctl -u thumb-review" >&2; exit 1; }
# The two links, kept on the server for whoever set it up.
( . "$ENVF"; umask 077; printf 'Reviewers:  https://%s/?k=%s\nAgent:      https://%s/inbox?a=%s\n' "$FQDN" "$REVIEW_KEY" "$FQDN" "$AGENT_KEY" > /root/thumb-review-links.txt )
grep -E '^(REVIEW_KEY|AGENT_KEY)=' "$ENVF"
