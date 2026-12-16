# Hints: Class 16

- **Task 1:** `--rm` removes the container when it exits.
- **Task 4:** `docker container prune` removes stopped containers only. It does not touch running ones, volumes, or images.
- **Task 5:** `docker ps --format "{{.ID}} {{.Image}}"` and `docker inspect --format '{{.Image}}'`.
- **Task 6:** `restart` keeps the container's writable layer. `rm` throws it away.
- **Task 8:** `docker inspect c --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'`.
- **Task 9:** `-P` publishes all exposed ports to random host ports. See them in `docker ps`.
- **Task 10:** Without `-p`, the port is not published. `docker rm -f web`, then run again with `-p 8080:80`.
- **Task 11:** `docker inspect broken --format '{{.State.ExitCode}}'`.
- **Task 12:** Exit code 137 means the process received SIGKILL, often from the out-of-memory killer.
- **Task 13:** Layers are shared and read-only. Each container only adds a thin writable layer.
