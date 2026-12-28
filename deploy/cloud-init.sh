#!/bin/bash
# Paste into a new droplet's "User data" (Ubuntu 24.04) with FQDN set to the site's name.
# The droplet installs the site by itself on first boot; the two links land in /root/thumb-review-links.txt.
FQDN=review.example.com
exec > /root/thumb-review-setup.log 2>&1
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get -o DPkg::Lock::Timeout=600 -y -qq update
apt-get -o DPkg::Lock::Timeout=600 -y -qq install git curl
curl -fsSL https://raw.githubusercontent.com/maceip/thumb-review/main/deploy/install.sh | FQDN="$FQDN" IN_CLOUD_INIT=1 bash
