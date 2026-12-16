# Hints: Class 18

- **Task 1:** Default networks: `bridge`, `host`, `none`.
- **Task 2:** `docker run --rm -v v1:/d alpine sh -c "echo hi > /d/f"`, then `docker run --rm -v v1:/d alpine cat /d/f`.
- **Task 3:** `:ro` at the end of the mount makes it read-only.
- **Task 5:** Postgres keeps data in `/var/lib/postgresql/data`.
- **Task 6:** Use `tar czf` into a bind-mounted folder, and `tar xzf` to restore into a new volume.
- **Task 7:** Containers can talk only if they share a network.
- **Task 9:** `127.0.0.1:` limits the published port to the host itself.
- **Task 10:** Pass `-e POSTGRES_PASSWORD=...`.
- **Task 11:** Is the app on the same user-defined network? Is the service name spelled right? Did the app start before the database was ready?
- **Task 12:** A volume keeps files on one host. S3 (or EFS) keeps them across hosts and deploys.
- **Task 13:** `docker volume prune` removes volumes not used by any container.
