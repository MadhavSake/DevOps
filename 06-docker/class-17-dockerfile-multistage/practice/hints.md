# Hints: Class 17

- **Task 2:** `COPY` only copies. `ADD` also unpacks archives and fetches URLs, which surprises people. Prefer `COPY`.
- **Task 3:** `EXPOSE` documents the port. You still need `-p` (or a Kubernetes Service) to publish it.
- **Task 5:** Copy `requirements.txt`, run `pip install`, then copy the code.
- **Task 6:** `docker history --no-trunc devops-sample:1.0 | sort`. The dependency layer is usually the largest.
- **Task 7:** Some Python wheels are built for glibc, so on musl (alpine) pip may compile them from source.
- **Task 8:** `ARG` exists only at build time. `ENV` keeps the value in the running container.
- **Task 9:** The shell form runs your app under `sh -c`, so SIGTERM may not reach it, and `docker stop` waits for the 10 second timeout.
- **Task 10:** The context is the folder you pass at the end of `docker build`. `COPY` cannot go above it.
- **Task 11:** Each instruction makes a layer. A later `RUN rm` adds a new layer, but the earlier layer still contains the file.
- **Task 12:** `CGO_ENABLED=0 go build -o /app` produces a static binary that runs in `scratch`.
- **Task 13:** `docker inspect --format '{{.State.Health.Status}}' name`.
