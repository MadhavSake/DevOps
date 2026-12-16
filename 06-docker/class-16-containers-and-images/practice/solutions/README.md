# Solutions: Class 16

**1.** It prints `hi` and the container is deleted when it exits. Without `--rm`, a stopped container stays in `docker ps -a`.

**2.**
```bash
docker run -d --name web9090 -p 9090:80 nginx:1.27
curl -s localhost:9090 | head -n 3
```

**3.** `docker ps` shows running containers. `docker ps -a` also shows stopped (exited) ones.

**4.** `docker container prune` deletes all stopped containers. It does not delete running containers, images, or volumes.

**5.**
```bash
docker run -d --name w1 -p 8081:80 nginx:1.27
docker run -d --name w2 -p 8082:80 nginx:1.27
docker ps --format "{{.ID}} {{.Image}} {{.Names}}"
docker inspect w1 w2 --format '{{.Name}} {{.Image}}'
```

**6.**
```bash
docker run -d --name t alpine sleep 600
docker exec t sh -c "echo hi > /f.txt"
docker restart t && docker exec t cat /f.txt      # still there
docker rm -f t && docker run -d --name t alpine sleep 600
docker exec t cat /f.txt                          # No such file
```
Restart keeps the container's writable layer. Removing the container deletes it.

**7.** `docker run -d --name e -e MODE=test alpine sleep 600 && docker exec e env | grep MODE`

**8.** `docker inspect e --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'`

**9.** `-P` publishes every `EXPOSE`d port to a random high host port. `docker ps` shows the mapping, for example `0.0.0.0:32768->80/tcp`.

**10.** The port was never published. Fix 1: `docker rm -f web && docker run -d --name web -p 8080:80 nginx`. Fix 2: get the IP with `docker inspect` and `curl http://<ip>:80` (works on Linux hosts, not from Docker Desktop's Windows side).

**11.** `docker ps -a` shows `Exited (3)`. `docker logs broken` is empty. `docker inspect broken --format '{{.State.ExitCode}}'` prints `3`. The command itself exited with code 3.

**12.** Exit code 137 = 128 + 9: the kernel's out-of-memory killer sent SIGKILL because the process went above the container memory limit.

**13.** Images are made of read-only layers shared by all containers of that image. Each container adds only a small writable layer on top (copy-on-write), so 100 containers share the same base layers on disk.
