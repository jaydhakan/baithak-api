# Baithak API

> **Moved.** The API now lives in [`jaydhakan/baithak`](https://github.com/jaydhakan/baithak), under `api/`, with its
> history. This repository is archived and only keeps the original commit ids.

Backend for Baithak (https://play.vectanix.com), the scorekeepers for the card games a group plays at a real
table: invite-only accounts, one player registry for every game, sync of games played offline, leaderboards,
stats, achievements, awards, seasons, Sikke, Wrapped, live table links and shareable recaps.

The games: **Kachuful** and **Kaali Teeri** (scored on one phone and synced), **Spades** (scored on one phone, or
played online with the server dealing), and **Ishaara**, a word game the server deals and referees.

FastAPI + PostgreSQL 16, Python 3.12 with uv. Same origin as the app (`/api`), cookie sessions.

- **The contract:** the API as built; browse it at `/api/docs` when running. Changes are requested by the app in its `backend-requests.md`.
- **To deploy:** push to `main`; `.github/workflows/deploy.yml` tests, uploads a release to `/srv/baithak/production`
  on the VPS, migrates and restarts `baithak-api@production`. **How to work on it:** [CLAUDE.md](CLAUDE.md).

## Run it locally

```sh
cp .env.example .env
make dev        # Postgres 16 in Docker (port 5433), migrations, API on http://127.0.0.1:8000
make verify     # ruff, mypy --strict, pytest against real Postgres
```

Demo data: `uv run python -m app.cli seed-demo --reset` (prints accounts and links).
Docs: http://127.0.0.1:8000/api/docs.

Performance: `make load` (5,000 games through the real upload path), then `make perf`.
