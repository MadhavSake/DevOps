# Class 16: Containers and Images

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 02, 03, and 11 (Docker Desktop works in Ubuntu)

A container packages an app with everything it needs, so it runs the same on your laptop, in CI, and in production. Kubernetes (Weeks 5 to 6) runs containers, so this is the base of the second half of the course.

## 1. The problem containers solve

"It works on my machine" happens because machines differ: OS, library versions, config. A container ships the app **and** its dependencies together.

## 2. Containers vs virtual machines

| | Virtual machine | Container |
|---|-----------------|-----------|
| Includes | A full guest OS and kernel | App + libraries. Shares the host kernel |
| Size | GBs | MBs |
| Start time | Minutes | Seconds or less |
| Isolation | Strong (hardware level) | Process level (namespaces, cgroups) |
| Use | Different OS, strong isolation | Packaging and running apps |

A container is a normal Linux process with limits and a private view of the system:

- **Namespaces:** its own process list, network, filesystem view.
- **cgroups:** limits on CPU and memory.

## 3. Image vs container

- An **image** is a read-only template made of **layers**. Think of it as a class.
- A **container** is a running (or stopped) instance of an image. Think of it as an object.
- Many containers can start from one image.

```
Image (layers, read-only)  --docker run-->  Container (thin writable layer on top)
```

## 4. Docker architecture

```
docker CLI  --->  Docker daemon (dockerd)  --->  containerd / runc  --->  containers
                         |
                         +--> registry (Docker Hub, ECR, ...)  pull / push
```

## 5. Image names and tags

`registry/repository:tag`, for example `docker.io/library/nginx:1.27`.

- The tag is a label. `latest` is just a tag, not "the newest". It changes over time, so avoid it in production.
- A **digest** (`nginx@sha256:...`) points to exactly one image. Use it when you need exact reproducibility.

## 6. Everyday commands

| Command | Use |
|---------|-----|
| `docker run hello-world` | Run a container |
| `docker run -d --name web -p 8080:80 nginx` | Detached, named, publish host port 8080 to container port 80 |
| `docker run --rm -it ubuntu:24.04 bash` | Interactive shell, removed on exit |
| `docker run -e KEY=value ...` | Set an environment variable |
| `docker ps`, `docker ps -a` | Running, all containers |
| `docker logs -f web` | Follow logs |
| `docker exec -it web sh` | Open a shell in a running container |
| `docker stop web`, `docker rm web` | Stop, remove |
| `docker images`, `docker pull nginx` | Local images, download an image |
| `docker inspect web` | Full details as JSON |
| `docker stats` | Live CPU and memory |
| `docker history nginx` | The layers of an image |
| `docker system prune` | Remove unused data (careful) |

Resource limits: `docker run --memory 256m --cpus 0.5 ...`

## 7. Port publishing

`-p 8080:80` means: host port 8080 forwards to container port 80. Without `-p`, the container port is not reachable from outside the host.

## Real projects

- Every Kubernetes pod runs one or more containers
- CI builds an image per commit and pushes it to a registry (ECR)
- Containers make dev, test, and production match
- Debugging production uses the same ideas: `logs`, `exec`, `inspect`

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Using `latest` in production | Pin a version tag, or a digest |
| Storing data inside a container | Use volumes (Class 18). Container storage is lost on `rm` |
| Forgetting `-p` | The container runs but you cannot reach it |
| Running `docker system prune -a` carelessly | It deletes unused images, so only run it when you mean it |
| Treating a container like a VM (ssh in, patch by hand) | Rebuild the image and replace the container |
| Running as root inside the container | Use a non-root user (Class 17) |

## Recap

- A container is an isolated process that shares the host kernel. An image is its read-only template.
- Tags are labels. Pin versions.
- `run`, `ps`, `logs`, `exec`, `stop`, `rm` are the daily commands.
- Containers are disposable. Data belongs in volumes.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
