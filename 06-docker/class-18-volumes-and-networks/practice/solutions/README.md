# Solutions: Class 18

**1.** `docker volume ls`, `docker network ls`. Default networks: `bridge`, `host`, `none`.

**2.**
```bash
docker volume create v1
docker run --rm -v v1:/d alpine sh -c "echo hi > /d/f"
docker run --rm -v v1:/d alpine cat /d/f        # hi
```

**3.** `docker run --rm -v $(pwd):/data:ro alpine sh -c "touch /data/x"` fails with `Read-only file system`.

**4.** A named volume is managed by Docker, portable, and good for data that must persist (databases). A bind mount maps a host folder, good for development (edit code on the host) and for config files.

**5.**
```bash
docker run -d --name pg -e POSTGRES_PASSWORD=devpass -v pgdata:/var/lib/postgresql/data postgres:16
sleep 5
docker exec pg psql -U postgres -c "create table t(i int); insert into t values (1);"
docker rm -f pg
docker run -d --name pg -e POSTGRES_PASSWORD=devpass -v pgdata:/var/lib/postgresql/data postgres:16
sleep 5
docker exec pg psql -U postgres -c "select * from t;"     # one row
```

**6.**
```bash
docker run --rm -v pgdata:/data -v "$(pwd)":/backup alpine tar czf /backup/pgdata.tgz -C /data .
docker volume rm pgdata
docker volume create pgdata
docker run --rm -v pgdata:/data -v "$(pwd)":/backup alpine tar xzf /backup/pgdata.tgz -C /data
```
Stop the database container before copying its data, or use `pg_dump` for a consistent backup.

**7.** A and B share net1, so A and B reach each other. A and C share net2. B and C share no network, so they cannot reach each other.

**8.** `docker network inspect appnet --format '{{range .IPAM.Config}}{{.Subnet}}{{end}}'` and the `Containers` section.

**9.** `127.0.0.1:8080:80` is reachable only from the host. `8080:80` listens on all host interfaces, so other machines can reach it.

**10.** The logs say the database is uninitialized and no superuser password is set. Add `-e POSTGRES_PASSWORD=devpass`.

**11.** (1) Network: check `docker inspect web` and `docker network inspect` to see both containers are on the same user-defined network. (2) Name: the DNS name is the container or Compose service name, so check the spelling. (3) Timing: the app started before the DB was ready, so add a health check and retry logic or `depends_on` with `condition: service_healthy`.

**12.** Fix 1: a volume for the uploads folder (works only for one host). Fix 2: store uploads in S3 and keep the container stateless. In AWS, S3 is preferred because it works across many hosts and deployments, and it is durable.

**13.**
```bash
docker volume create temp
docker run --rm -v temp:/d alpine sh -c "echo keep > /d/f"
docker volume prune -f      # temp is unused, so it is deleted with its data
docker volume ls
```
Safety rule: list with `docker volume ls`, check what is unused, and back up before `prune`. Never prune on a server that holds data.
