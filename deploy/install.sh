#!/usr/bin/env bash
# Install or update Thumb review on a server, as root, in one line:
#   curl -fsSL https://raw.githubusercontent.com/maceip/thumb-review/main/deploy/install.sh | FQDN=thumb.example.com bash
# Point the name's A record at the server first so the certificate can be issued. Optional: NOTIFY_WEBHOOK=<Slack-style URL>.
set -euo pipefail
: "${FQDN:?usage: curl -fsSL .../deploy/install.sh | FQDN=thumb.example.com bash}"
[ "$(id -u)" = 0 ] || { echo "run as root (pipe into: sudo FQDN=$FQDN bash)" >&2; exit 1; }
REPO=https://github.com/maceip/thumb-review; DIR=/opt/thumb-review
command -v git >/dev/null || { apt-get -o DPkg::Lock::Timeout=600 -y -qq update; apt-get -o DPkg::Lock::Timeout=600 -y -qq install git >/dev/null; }
if [ -d "$DIR/.git" ]; then
  git -C "$DIR" fetch -q --depth 1 origin main; git -C "$DIR" reset -q --hard FETCH_HEAD
else
  rm -rf "$DIR.new"; git clone -q --depth 1 "$REPO" "$DIR.new"
  [ ! -e "$DIR" ] || mv "$DIR" "$DIR.old.$(date +%s)"
  mv "$DIR.new" "$DIR"
fi
FQDN="$FQDN" NOTIFY="${NOTIFY_WEBHOOK:-}" IN_CLOUD_INIT="${IN_CLOUD_INIT:-}" bash "$DIR/deploy/remote-setup.sh"
