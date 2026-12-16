# Hints: Class 19

- **Task 1:** `config` resolves variables, merges files, and reports syntax errors.
- **Task 4:** `aws ecr get-login-password | docker login ...`. The token lasts 12 hours.
- **Task 5:** Postgres needs `POSTGRES_PASSWORD`. A health check can use `pg_isready -U postgres`.
- **Task 6:** Compose reads `.env` automatically. Add `.env` to `.gitignore`.
- **Task 7:** `docker compose exec redis pkill redis-server`, then `docker compose ps`.
- **Task 9:** Compose automatically merges `compose.yaml` and `compose.override.yaml`.
- **Task 10:** Retry with a short delay, or let the platform wait for readiness.
- **Task 11:** The registry host includes the account ID and region. Check `echo $REGISTRY`.
- **Task 12:** Use two rules with `tagStatus` `tagged` (with `tagPrefixList`) and `untagged` with `sinceImagePushed`.
- **Task 13:** `latest` moves. An immutable version tag or a digest does not.
