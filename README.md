# PJ1 MASTER — Private Jet One

Everything PJ1 in one place. **Home: `D:\PJ1-MASTER\`** (moved from OneDrive Desktop 2026-06-11 — work here directly; the old OneDrive copy `PJ1-MASTER-MOVED-TO-D--DELETE-ME` is stale and safe to delete). **Live:** https://privatejetone.vip (since 2026-06-10).

> D: is exFAT — new git repos here need `git config --global --add safe.directory <path>` (already done for `jet` and `landers/private-jetone`).

## Layout

| Folder | What's in it |
|---|---|
| `jet\` | The platform monorepo — FastAPI + MongoDB backend, React frontend. Git: github.com/ms478293/jet (private). Deploy kit in `jet\deploy\` (prod compose, Caddyfile, bootstrap/update/backup scripts, `cloudflare-setup.ps1`, GO-LIVE.md runbook). Secrets: `jet\deploy\.env.cloudflare.local` (Cloudflare token + Resend key, gitignored). Local venv: `jet\.venv` (Python 3.11.9). |
| `docs\` | PJ1-MASTER-EXECUTION-PLAN, PJ1-BUILD-REPORT, PJ1-GROWTH-ANALYSIS, PJ1-OSS-CATALOG, PJ1-OPENSOURCE-ARSENAL, PJ1-AI-DEVELOPER-AGREEMENT, Emergent build prompt, open-source manifest. |
| `design\` | Early HTML mockups (index, canvas, architecture). |
| `landers\` | Marketing sites: `private-jetone\` (hand-built GSAP luxury site, own .git — **overhauled 2026-06-11**, commit `8bc96f4`: all duplicate sections/animations removed, preloader failsafes, 28MB→3.3MB, Playwright-verified; preview: `python -m http.server 8801 --directory landers\private-jetone`) and `jesko-jets\` (second PJ1 lander, Next.js/framer-motion export — serve the PARENT folder and browse `/jesko-jets/`). `_graveyard\` holds quarantined dead files (recoverable). Candidates for the 50 exact-match-domain landers. NOT yet deployed — live `/` still shows the ops login. |
| `previews\` | Screenshots: live-site pages (`live-*.png`), lander before/after (`lander-*.png`, `drive-*.png`), jeskojets.com reference (`ref-jeskojets.png`). |
| `review-artifacts\` | Audit digest, review screenshots, md2pdf helper. |
| `.claude\` | Claude Code project settings for this folder. |

## Production

- **VPS:** Hostinger `2.25.193.50` (Ubuntu 24.04, srv1745558), stack at `/opt/pj1os`, 5 containers: mongo / backend / worker / frontend / caddy.
- **DNS/TLS:** Cloudflare (SSL strict), apex + www proxied to VPS, Caddy auto-TLS.
- **Email:** Resend, real mode, `ops@privatejetone.vip` (apex domain verified). `sales@privatejetone.vip` = Zoho mailbox; all 50 .coms route `sales@<domain>` to it.
- **Domains:** 50 exact-match .coms on Cloudflare Registrar (expire 2027-06-09) + privatejetone.vip. Placeholder DNS on the 50; redirect rules still pending (token perms).

## Local dev

- Mongo 7.0.14 (left outside this folder — infrastructure): `C:\Users\tjfal\mongo-dl\...\bin\mongod.exe --replSet rs0` on 127.0.0.1:27017, data `C:\Users\tjfal\mongo-data`.
- Tests from `jet\`: set `PYTHONPATH=backend`, run pytest. Last verified: 464 green (434 backend + 30 frontend vitest).

## Working from the MacBook (portable drive)

This folder travels between the Windows PC and the MacBook. One-time setup per Mac:

1. The drive mounts at `/Volumes/<drive-name>/PJ1-MASTER`.
2. Git ownership exceptions (exFAT): `git config --global --add safe.directory /Volumes/<drive-name>/PJ1-MASTER/jet` and the same for `.../landers/private-jetone`.
3. Python venv is per-OS — the existing `jet/.venv` is Windows-only. Create a Mac one: `cd jet && python3 -m venv .venv-mac && .venv-mac/bin/pip install -r backend/requirements.txt` (resolves on public PyPI).
4. MongoDB: `brew install mongodb-community@7` (or docker) and run with `--replSet rs0` on 127.0.0.1:27017, then one-time `rs.initiate()` in mongosh.
5. Lander preview: `python3 -m http.server 8801 --directory landers/private-jetone`.
6. Claude Code: start it from this folder — `CLAUDE.md` here carries the full project context on any machine.

## Open items (as of 2026-06-11)

1. **5 unpushed local commits** (`16e6c44` → `d62a123`): run `git push origin main` from `jet\`. Prod server was already patched identically via sed, so this is git hygiene, not a prod fix.
2. **50-domain redirects:** edit the CF token to add `Account → Bulk URL Redirects → Edit` and `Zone → Dynamic URL Redirects → Edit`, then re-run `jet\deploy\cloudflare-setup.ps1 -VpsIp 2.25.193.50 -Apply`.
3. **Rotate the VPS root password** (was shared in chat).
4. Optional cred flips (env-only + `docker compose up -d --force-recreate backend worker`): Twilio (SMS/voice paging), healthchecks.io deadman URL, `ANTHROPIC_API_KEY` (LLM quote summaries), `EMPTY_LEG_FEED_URL` (empty-leg ingester is dark without it).

Note: original `private-jetone` lander copy still sits in `Downloads\jesko-previews\` — a process had it locked during the move, so it was copied instead. Safe to delete once unlocked.
