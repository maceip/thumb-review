# Thumb review

A site you host. It shows every screen, the Thumb components and the notes, and anyone with the link can pin comments on them.

## Run

    node server.js          # Node 18 or later, nothing to install
    open http://localhost:8787

## Deploy to DigitalOcean

    DIGITALOCEAN_TOKEN=<token> bash deploy/digitalocean.sh review.<your-domain>

The domain's zone must already be in DigitalOcean DNS. The script:

1. finds the zone, and shows the droplet's size and monthly price before creating anything;
2. creates a droplet tagged `thumb-review` (or reuses it; `DROPLET_IP=<address>` targets a server you already have);
3. creates or repoints the A record;
4. uploads the site, runs it under systemd behind Caddy with HTTPS, and generates the two keys on the server;
5. prints the reviewers' link and the agent link.

Run it again to push a new version; keys and comments stay. It also accepts the token as `DIGITALOCEAN_ACCESS_TOKEN` or `DO_API_KEY`. The API logic was run against a stand-in for the DigitalOcean API; the server setup has not been run on a real droplet yet.

## Settings

| Env | Meaning |
| --- | --- |
| `PORT` | Port to listen on. Default 8787. |
| `DATA_DIR` | Folder for `comments.json`. Default `./data`. Must survive restarts. |
| `REVIEW_KEY` | Reviewers' secret. The site opens through `https://<host>/?k=<key>`; the key becomes a cookie on first visit. Unset means open to anyone. |
| `AGENT_KEY` | The agent's secret. `https://<host>/inbox?a=<key>` signs the agent in; what it posts is marked as Claude's. |
| `PUBLIC_URL` | `https://<host>`, used for links in notifications. |
| `NOTIFY_WEBHOOK` | Slack-style webhook. Every new reviewer comment is posted to it as `{"text": ...}`. |

## Comments

Reviewers press Comment and click a spot. A pin stores the exact point, and the feeds give it in the screen's own pixels together with the part under it, for example `pin at 100, 257 px of 390 x 844, on tb-live-title "On your Lock Screen"`.

| Path | For | Returns |
| --- | --- | --- |
| `/inbox` | agent | Threads with reviewer activity since the last "seen" mark, then the other open threads. Each has a reply box, "Reply and resolve", and "Resolve". Plain HTML forms. |
| `/api/agent/inbox.md` | agent | The new threads as text. |
| `/api/feed.md`, `/api/feed.json` | anyone signed in | All open threads. |
| `/api/comments` | anyone signed in | Every comment, resolved ones included. |

## Changing what the site shows

- `source/ds/project` is Thumb: tokens, components, fonts, Android and Compose files.
- `source/canvas/project` holds the 68 screens and `canvas.json`, which orders them into pages.
- `source/originals` holds the first-round sketches.
- `public/notes.html` is the Notes page, edited by hand. Each `<section id>` is one commentable block.

After a change to `source/`:

    python3 tools/build.py

The generator scripts in `source/ds/*.py` and `source/canvas/*.py` produced those folders. They still carry the paths of the workspace they were written in, so they need their paths changed before they run from here.
