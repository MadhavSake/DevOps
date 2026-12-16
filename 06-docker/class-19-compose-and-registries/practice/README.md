# Practice: Class 19

## 🟢 Easy

1. What does `docker compose config` show, and why is it useful?
2. Start the stack, then use `docker compose logs -f` and `docker compose exec redis redis-cli get hits`.
3. What is the difference between `docker compose down` and `docker compose down -v`?
4. Which AWS command logs Docker in to ECR, and how long does the login last?

## 🟡 Medium

5. Add a PostgreSQL service with a named volume and a health check to the compose file. Do not publish its port. Make `web` depend on it.
6. Move `APP_VERSION` to a `.env` file next to `compose.yaml`. Confirm `.env` is ignored by Git.
7. Add `restart: unless-stopped` to both services. Kill the Redis process in its container and watch Compose restart it.
8. Tag the same image with a version (`1.0.1`) and a short Git SHA, and push both tags to the local registry. Explain why both are useful.
9. Create a second compose file `compose.override.yaml` that mounts the source code for development. Run `docker compose up` and show that Compose merges the files.

## 🔴 Hard

10. Break-and-fix: `web` starts before Redis is ready and returns 500 on the first request. Reproduce it by removing the `depends_on` condition, then fix it two ways (health check, and retry logic in the app).
11. Break-and-fix: `docker push` to ECR says `no basic auth credentials`. List three reasons (expired login, wrong registry host, wrong region) and how to check each.
12. Write a lifecycle policy that keeps the last 10 images tagged `release-` and deletes untagged images after 1 day. Explain the cost effect.
13. Scenario: a coworker pulled `myapp:latest` last week and today's `latest` behaves differently. Explain what happened and the tagging and ECR settings you would use to prevent it.

## Self-check

- I can write a Compose file with a health check and a volume.
- I know `down` keeps data and `down -v` deletes it.
- I tag with version and SHA and I log in to ECR with `get-login-password`.

Solutions: [solutions/README.md](solutions/README.md)
