#!/usr/bin/env bash
# Deploys Thumb review to a DigitalOcean droplet and points an A record at it.
#
#   DIGITALOCEAN_TOKEN=... deploy/digitalocean.sh review.example.com
#
# The domain's zone must already be in DigitalOcean DNS. The token may also be in
# DIGITALOCEAN_ACCESS_TOKEN or DO_API_KEY. Run it again any time to push a new version.
# Options (env): DROPLET_NAME=thumb-review REGION=nyc3 SIZE=s-1vcpu-1gb IMAGE=ubuntu-24-04-x64
#   SSH_PUB=~/.ssh/id_ed25519.pub   DROPLET_IP=<an existing server's address, skips creating one>
#   NOTIFY_WEBHOOK=<Slack-style webhook URL>   ASSUME_YES=1
set -euo pipefail

FQDN="$(printf '%s' "${1:-}" | tr 'A-Z' 'a-z')"; FQDN="${FQDN%.}"
[ -n "$FQDN" ] || { echo "usage: DIGITALOCEAN_TOKEN=... $0 review.example.com" >&2; exit 2; }
TOKEN="${DIGITALOCEAN_TOKEN:-${DIGITALOCEAN_ACCESS_TOKEN:-${DO_API_KEY:-}}}"
[ -n "$TOKEN" ] || { echo "Set DIGITALOCEAN_TOKEN (or DIGITALOCEAN_ACCESS_TOKEN, or DO_API_KEY) first." >&2; exit 2; }
API="${DO_API:-https://api.digitalocean.com}"
NAME="${DROPLET_NAME:-thumb-review}"; REGION="${REGION:-nyc3}"; SIZE="${SIZE:-s-1vcpu-1gb}"; IMAGE="${IMAGE:-ubuntu-24-04-x64}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=accept-new)

die() { echo "error: $*" >&2; exit 1; }
for c in curl ssh tar python3; do command -v "$c" >/dev/null || die "missing command: $c"; done
[ -f "$ROOT/server.js" ] && [ -d "$ROOT/public" ] || die "run this from the unzipped thumb-review folder"
confirm() { [ "${ASSUME_YES:-}" = 1 ] && return 0; printf '%s [y/N] ' "$1"; read -r a; [ "$a" = y ] || [ "$a" = Y ]; }

# The token goes to curl through a private file, so it never shows in the process list.
HDR="$(mktemp)"; OUT="$(mktemp)"; trap 'rm -f "$HDR" "$OUT"' EXIT
chmod 600 "$HDR"; printf 'Authorization: Bearer %s\n' "$TOKEN" > "$HDR"
api() { # method path [json]
  local code
  if [ -n "${3:-}" ]; then code="$(curl -sS -o "$OUT" -w '%{http_code}' -X "$1" -H @"$HDR" -H 'Content-Type: application/json' -d "$3" "$API$2")"
  else code="$(curl -sS -o "$OUT" -w '%{http_code}' -X "$1" -H @"$HDR" "$API$2")"; fi
  if [ "$code" -ge 300 ]; then echo "DigitalOcean API: $1 $2 returned HTTP $code" >&2; cat "$OUT" >&2; echo >&2; return 1; fi
  cat "$OUT"
}
py() { python3 -c "$@"; }

api GET /v2/account >/dev/null 2>&1 || die "DigitalOcean refused the token (or the API is unreachable)"

# 1. The DNS zone that covers the name
ZONE="$(api GET '/v2/domains?per_page=200' | FQDN="$FQDN" py '
import json, os, sys
f = os.environ["FQDN"]; names = [d["name"].lower() for d in json.load(sys.stdin)["domains"]]
m = [n for n in names if f == n or f.endswith("." + n)]
print(max(m, key=len) if m else "")')"
[ -n "$ZONE" ] || die "no domain in this DigitalOcean account covers $FQDN"
if [ "$FQDN" = "$ZONE" ]; then REC='@'; else REC="${FQDN%."$ZONE"}"; fi

# 2. The machine
IP="${DROPLET_IP:-}"
if [ -z "$IP" ]; then
  FOUND="$(api GET "/v2/droplets?tag_name=$NAME&per_page=10" | py '
import json, sys
for d in json.load(sys.stdin)["droplets"]:
    ips = [n["ip_address"] for n in d["networks"]["v4"] if n["type"] == "public"]
    print(d["id"], ips[0] if ips else ""); break')"
  if [ -n "$FOUND" ]; then
    ID="${FOUND%% *}"; IP="${FOUND#* }"; echo "Using existing droplet $NAME ($IP)"
  else
    PUB="${SSH_PUB:-}"
    if [ -z "$PUB" ]; then for f in "$HOME/.ssh/id_ed25519.pub" "$HOME/.ssh/id_ecdsa.pub" "$HOME/.ssh/id_rsa.pub"; do [ -f "$f" ] && { PUB="$f"; break; }; done; fi
    [ -n "$PUB" ] && [ -f "$PUB" ] || die "no SSH public key found; set SSH_PUB=/path/to/key.pub"
    KEYID="$(api GET '/v2/account/keys?per_page=200' | PUB="$PUB" py '
import json, os, sys
mine = open(os.environ["PUB"]).read().split()[:2]
for k in json.load(sys.stdin)["ssh_keys"]:
    if k["public_key"].split()[:2] == mine: print(k["id"]); break')"
    PRICE="$(api GET '/v2/sizes?per_page=200' | SIZE="$SIZE" REGION="$REGION" py '
import json, os, sys
for s in json.load(sys.stdin)["sizes"]:
    if s["slug"] == os.environ["SIZE"]:
        if os.environ["REGION"] not in s["regions"]: sys.exit("size %s is not offered in %s" % (s["slug"], os.environ["REGION"]))
        print("$%s/month, %s MB RAM, %s GB disk" % (s["price_monthly"], s["memory"], s["disk"])); break
else: sys.exit("unknown size " + os.environ["SIZE"])')"
    confirm "Create droplet $NAME ($SIZE in $REGION: $PRICE) and point $FQDN at it?" || die "stopped"
    if [ -z "$KEYID" ]; then
      KEYID="$(api POST /v2/account/keys "$(PUB="$PUB" NAME="$NAME" py 'import json, os; print(json.dumps({"name": os.environ["NAME"] + "-deploy", "public_key": open(os.environ["PUB"]).read().strip()}))')" | py 'import json, sys; print(json.load(sys.stdin)["ssh_key"]["id"])')"
      echo "Added $PUB to the DigitalOcean account"
    fi
    BODY="$(NAME="$NAME" REGION="$REGION" SIZE="$SIZE" IMAGE="$IMAGE" KEYID="$KEYID" py 'import json, os; e = os.environ; print(json.dumps({"name": e["NAME"], "region": e["REGION"], "size": e["SIZE"], "image": e["IMAGE"], "ssh_keys": [int(e["KEYID"])], "tags": [e["NAME"]], "monitoring": True}))')"
    ID="$(api POST /v2/droplets "$BODY" | py 'import json, sys; print(json.load(sys.stdin)["droplet"]["id"])')"
    printf 'Creating droplet %s' "$ID"
    for _ in $(seq 1 60); do
      IP="$(api GET "/v2/droplets/$ID" | py '
import json, sys
d = json.load(sys.stdin)["droplet"]; ips = [n["ip_address"] for n in d["networks"]["v4"] if n["type"] == "public"]
print(ips[0] if d["status"] == "active" and ips else "")')"
      [ -n "$IP" ] && break; printf '.'; sleep "${POLL:-5}"
    done; echo
    [ -n "$IP" ] || die "droplet $ID did not become active in time"
  fi
fi
[ -n "$IP" ] || die "no address for the machine"

# 3. The A record
RECS="$(api GET "/v2/domains/$ZONE/records?type=A&name=$FQDN&per_page=50" | py 'import json, sys; print(" ".join(str(r["id"]) + ":" + r["data"] for r in json.load(sys.stdin)["domain_records"]))')"
DATA="$(IP="$IP" REC="$REC" py 'import json, os; print(json.dumps({"type": "A", "name": os.environ["REC"], "data": os.environ["IP"], "ttl": 300}))')"
if [ -z "$RECS" ]; then
  api POST "/v2/domains/$ZONE/records" "$DATA" >/dev/null; echo "A record: $FQDN -> $IP"
elif [ "$RECS" = "${RECS%% *}" ] && [ "${RECS#*:}" = "$IP" ]; then
  echo "A record already points $FQDN at $IP"
else
  confirm "$FQDN already has A record(s) [$RECS]. Repoint the first one to $IP?" || die "stopped; DNS left as it was"
  api PUT "/v2/domains/$ZONE/records/${RECS%%:*}" "$DATA" >/dev/null; echo "A record: $FQDN -> $IP (was ${RECS%% *})"
fi
[ "${SKIP_SSH:-}" = 1 ] && { echo "SKIP_SSH=1: stopping before the upload"; exit 0; }

# 4. Upload and start
printf 'Waiting for SSH on %s' "$IP"
for _ in $(seq 1 40); do ssh "${SSH_OPTS[@]}" "root@$IP" true 2>/dev/null && { OKSSH=1; break; }; printf '.'; sleep 5; done; echo
[ "${OKSSH:-}" = 1 ] || die "could not SSH to root@$IP"
COPYFILE_DISABLE=1 tar -C "$ROOT" -czf - server.js package.json public | ssh "${SSH_OPTS[@]}" "root@$IP" 'mkdir -p /opt/thumb-review && tar --warning=no-unknown-keyword -xzf - -C /opt/thumb-review'
KEYS="$(ssh "${SSH_OPTS[@]}" "root@$IP" "FQDN=$(printf %q "$FQDN") NOTIFY=$(printf %q "${NOTIFY_WEBHOOK:-}") bash -s" < "$ROOT/deploy/remote-setup.sh")"
RK="$(printf '%s\n' "$KEYS" | sed -n 's/^REVIEW_KEY=//p')"; AK="$(printf '%s\n' "$KEYS" | sed -n 's/^AGENT_KEY=//p')"
printf '%s\n' "$KEYS" | grep -v -E '^(REVIEW_KEY|AGENT_KEY)=' || true

printf 'Waiting for https://%s' "$FQDN"
for _ in $(seq 1 36); do curl -fsS -m 8 "https://$FQDN/healthz" >/dev/null 2>&1 && { UP=1; break; }; printf '.'; sleep 5; done; echo
[ "${UP:-}" = 1 ] || echo "Not answering over HTTPS yet. DNS or the certificate may need a few more minutes; the service itself is running."
cat <<DONE

Reviewers:  https://$FQDN/?k=$RK
Agent:      https://$FQDN/inbox?a=$AK     (give this one to Claude only)
DONE
