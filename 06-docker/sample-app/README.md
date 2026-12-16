# Sample app

A tiny Flask web app used by all Docker classes.

| Path | What it does |
|------|--------------|
| `GET /` | JSON with a message, the version, a hit counter (needs Redis), and `host` (the container or Pod name) |
| `GET /health` | `{"status": "ok"}` for health checks |

Environment variables:

| Variable | Default | Meaning |
|----------|---------|---------|
| `PORT` | `8080` | Port to listen on |
| `APP_VERSION` | `dev` | Shown in the response |
| `REDIS_HOST` | (unset) | If set, the app counts hits in Redis |

Files:

| File | Purpose |
|------|---------|
| `app.py`, `requirements.txt` | The app and its pinned dependencies |
| `Dockerfile` | Good version: multi-stage, slim, non-root, health check |
| `Dockerfile.bad` | Naive version for comparison (large, root, poor caching) |
| `.dockerignore` | Keeps junk and secrets out of the build context |

Run without Docker (needs Python 3):

```bash
cd 06-docker/sample-app
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python app.py
curl http://localhost:8080/
```
