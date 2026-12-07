# Deploy files

What runs on the VPS, as installed there. Code deploys itself (`.github/workflows/deploy.yml` on every push to
`main`); these files change only by hand, and a change here must be copied to the server in the same task.

| Here                     | On the VPS                                 | What                                                       |
| ------------------------ | ------------------------------------------ | ---------------------------------------------------------- |
| `systemd/baithak-api@`   | `/etc/systemd/system/`                     | the API, `baithak-api@production` (port 8000)              |
| `systemd/baithak-*@`     | `/etc/systemd/system/`                     | the jobs and their timers (one CLI command each)           |
| `nginx/baithak-api.conf` | `/etc/nginx/snippets/`                     | `/api/`, `/r/`, `/l/` inside the play.vectanix.com site    |
| `sudoers/baithak`        | `/etc/sudoers.d/` (mode 440, `visudo -cf`) | lets CD restart the API and nothing else                   |
| `local/initdb.sql`       | (Docker Compose only)                      | the local test database                                    |

Releases live in `/srv/baithak/production/releases`, `current` points at the live one, and `shared/env` (owner
`deploy`, mode 600) is the only configuration. The database and its role are both `baithak_production`.

Install a unit: copy it, `systemctl daemon-reload`, then `systemctl enable --now baithak-<name>@production.timer`
(or `.service` for the API). `baithak-close-nights@` is here but not enabled on the server yet.
