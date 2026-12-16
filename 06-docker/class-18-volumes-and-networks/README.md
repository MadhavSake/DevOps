# Class 18: Volumes and Networks

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 11, 16, and 17

Containers are disposable, so data and connections need a plan. Volumes keep data. Networks let containers find each other. Both ideas return in Kubernetes as PersistentVolumes and Services.

## 1. Where data goes

A container has a thin writable layer. When the container is removed, that layer is gone. Data that must survive belongs **outside** the container:

| Type | What it is | Use for |
|------|------------|---------|
| **Named volume** | Storage managed by Docker (`-v data:/path`) | Databases, anything the app must keep |
| **Bind mount** | A host folder mapped into the container (`-v $(pwd):/path`) | Development: edit code on the host, run in the container |
| **tmpfs** | Memory only (`--tmpfs /tmp`) | Temporary or sensitive data |

```bash
docker volume create pgdata
docker run -d --name db -v pgdata:/var/lib/postgresql/data -e POSTGRES_PASSWORD=devpass postgres:16
docker volume ls
docker volume inspect pgdata
```

Remove the container, keep the volume. Start a new container with the same volume and the data is back.

Read-only mounts: `-v $(pwd)/config:/etc/app:ro`.

## 2. Docker networks

| Driver | What it does |
|--------|--------------|
| **bridge** (default) | Containers on one host talk through a virtual bridge. Published ports reach the outside |
| **user-defined bridge** | Same, plus **DNS by container name** |
| **host** | The container uses the host's network directly (Linux) |
| **none** | No network |

On the **default** bridge, containers can reach each other by IP only. On a **user-defined** bridge, a container can reach another by name:

```bash
docker network create appnet
docker run -d --name redis --network appnet redis:7-alpine
docker run --rm --network appnet redis:7-alpine redis-cli -h redis ping    # PONG
```

## 3. Publishing ports

- `-p 8080:80` publishes a container port on the host.
- Containers on the same network talk to each other on the **container port**, without publishing anything.
- Publish only what the outside world needs. A database usually should not be published.

## 4. Commands

| Command | Use |
|---------|-----|
| `docker volume ls`, `inspect`, `rm`, `prune` | Manage volumes |
| `docker network ls`, `inspect`, `create`, `rm` | Manage networks |
| `docker network connect net name` | Attach a running container to a network |
| `docker run --network net` | Start on a network |
| `docker run -v name:/path` | Mount a named volume |
| `docker cp name:/path ./local` | Copy files in or out |

Back up a volume:

```bash
docker run --rm -v pgdata:/data -v $(pwd):/backup alpine tar czf /backup/pgdata.tgz -C /data .
```

## 5. How this maps to Kubernetes and AWS

| Docker | Kubernetes | AWS |
|--------|-----------|-----|
| Named volume | PersistentVolume and PersistentVolumeClaim | EBS, EFS |
| User-defined network and DNS names | Service and cluster DNS | VPC networking |
| `-p` | Service type NodePort or LoadBalancer, Ingress | ALB, NLB |

## Real projects

- A database container with a named volume (and a plan to back it up)
- An app that reaches `redis` and `db` by name, as in Compose files and Kubernetes manifests
- Mounting config as read-only files
- Not publishing database ports to the internet

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Database without a volume | Data is lost when the container is removed. Use a volume |
| Reaching another container by `localhost` | `localhost` is the container itself. Use the service name |
| Relying on name resolution on the default bridge | Create a user-defined network |
| Publishing the database port | Keep it on the internal network |
| `docker volume prune` without checking | It deletes unused volumes and their data |
| A bind mount hides files already in the image folder | Mount to a path that does not shadow needed files |

## Recap

- Containers are disposable. Use volumes for data that must live on.
- User-defined networks give DNS names. Use the service name, not localhost.
- Publish only what must be reachable from outside.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
