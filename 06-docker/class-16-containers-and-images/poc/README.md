# POC 16: Run, inspect, and limit containers

**Goal:** Run containers, publish ports, read logs, open a shell, set limits, and look at image layers.
**Time:** 30 min
**Track:** Local (Docker Desktop with WSL integration). Cost: free.

## Check Docker

```bash
docker --version
docker run --rm hello-world
```

Expected: `Hello from Docker!`

## Part A: a web server

1. Run nginx in the background and publish a port:

   ```bash
   docker run -d --name web -p 8080:80 nginx:1.27
   docker ps
   curl -s http://localhost:8080 | head -n 5
   ```

   Expected: `Welcome to nginx!` in the HTML.

2. Logs and a shell:

   ```bash
   curl -s http://localhost:8080 > /dev/null
   docker logs web | tail -n 3
   docker exec -it web sh -c "cat /etc/os-release | head -n 2; ls /usr/share/nginx/html; exit"
   ```

3. Stop and remove it:

   ```bash
   docker stop web
   docker ps -a | grep web
   docker rm web
   ```

## Part B: the container is a process

```bash
docker run -d --name sleeper alpine sleep 600
docker top sleeper
docker inspect sleeper --format '{{.State.Pid}} {{.State.Status}}'
docker exec sleeper ps
docker rm -f sleeper
```

Notice that the container's `ps` shows only a few processes. That is the PID namespace at work.

## Part C: environment variables and disposable containers

```bash
docker run --rm -e GREETING="hello devops" alpine sh -c 'echo $GREETING'
docker run --rm alpine sh -c 'echo "I was here" > /tmp/note.txt && cat /tmp/note.txt'
docker run --rm alpine cat /tmp/note.txt || echo "gone: a new container starts from a clean image"
```

## Part D: resource limits

```bash
docker run -d --name limited --memory 64m --cpus 0.5 alpine sh -c "while true; do sleep 1; done"
docker stats --no-stream limited
docker rm -f limited
```

Optional: see an out-of-memory kill.

```bash
docker run --rm --memory 20m python:3.12-slim python -c "x = ' ' * 200_000_000; print('survived')"
echo "exit code: $?"
```

Expected: the process is killed (exit code 137).

## Part E: images and layers

```bash
docker pull nginx:1.27
docker images nginx
docker history nginx:1.27 | head -n 8
docker image inspect nginx:1.27 --format '{{.Size}} bytes, {{len .RootFS.Layers}} layers'
```

Compare the size of `alpine`, `python:3.12-slim`, and `python:3.12`:

```bash
docker pull alpine:3.20 && docker pull python:3.12-slim && docker pull python:3.12
docker images --format "table {{.Repository}}:{{.Tag}}\t{{.Size}}" | grep -E "alpine|python"
```

Write down which one you would use as a base for a small app and why.

## Verify

- You reached nginx on port 8080 and read its logs.
- A new container did not see the file from the old one.
- You saw exit code 137 for the memory-limit test (or can explain it).
- You can say how many layers `nginx:1.27` has.

## Cleanup

```bash
docker rm -f web sleeper limited 2>/dev/null
docker image prune -f
```
