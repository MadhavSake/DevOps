# POC 18: Keep data, connect by name

**Goal:** Prove that a volume keeps data, that a container on a user-defined network reaches another by name, and run the sample app against Redis.
**Time:** 30 min
**Track:** Local (Docker Desktop). Cost: free.

## Part A: data without and with a volume

1. Without a volume, the data is lost with the container:

   ```bash
   docker run -d --name r1 redis:7-alpine
   docker exec r1 redis-cli set color blue
   docker exec r1 redis-cli get color              # blue
   docker rm -f r1
   docker run -d --name r1 redis:7-alpine
   docker exec r1 redis-cli get color              # (nil): data is gone
   docker rm -f r1
   ```

2. With a named volume, the data survives:

   ```bash
   docker volume create redis-data
   docker run -d --name r2 -v redis-data:/data redis:7-alpine redis-server --save 1 1
   docker exec r2 redis-cli set color blue
   sleep 2
   docker exec r2 redis-cli save
   docker rm -f r2
   docker run -d --name r2 -v redis-data:/data redis:7-alpine
   docker exec r2 redis-cli get color              # blue
   docker rm -f r2
   ```

   Redis writes its snapshot into `/data`, and the volume keeps that folder.

3. Look at the volume:

   ```bash
   docker volume ls
   docker volume inspect redis-data --format '{{.Mountpoint}}'
   ```

## Part B: bind mount for development

```bash
mkdir -p ~/devops/site && echo "<h1>v1</h1>" > ~/devops/site/index.html
docker run -d --name site -p 8090:80 -v ~/devops/site:/usr/share/nginx/html:ro nginx:1.27
curl -s localhost:8090
echo "<h1>v2</h1>" > ~/devops/site/index.html
curl -s localhost:8090                         # shows v2 immediately
docker exec site sh -c 'echo x > /usr/share/nginx/html/x.txt' || echo "read-only mount: write refused"
docker rm -f site
```

## Part C: names on networks

1. On the **default** bridge, names do not resolve:

   ```bash
   docker run -d --name cache1 redis:7-alpine
   docker run --rm redis:7-alpine redis-cli -h cache1 ping || echo "cannot resolve cache1 on the default bridge"
   docker rm -f cache1
   ```

2. On a **user-defined** network, they do:

   ```bash
   docker network create appnet
   docker run -d --name redis --network appnet redis:7-alpine
   docker run --rm --network appnet redis:7-alpine redis-cli -h redis ping      # PONG
   ```

## Part D: the sample app with Redis

Use the image from Class 17 (`devops-sample:1.0`). If you do not have it, build it first from `06-docker/sample-app`.

```bash
docker run -d --name web --network appnet -p 8080:8080 \
  -e REDIS_HOST=redis -e APP_VERSION=1.0 devops-sample:1.0
curl -s localhost:8080/
curl -s localhost:8080/
curl -s localhost:8080/
```

Expected: `"hits"` goes 1, 2, 3. Redis is **not** published to the host. Check:

```bash
docker ps --format "table {{.Names}}\t{{.Ports}}"
docker network inspect appnet --format '{{range .Containers}}{{.Name}} {{.IPv4Address}}{{"\n"}}{{end}}'
```

Now try `REDIS_HOST=localhost`:

```bash
docker rm -f web
docker run -d --name web -p 8080:8080 -e REDIS_HOST=localhost devops-sample:1.0
curl -s -o /dev/null -w "%{http_code}\n" localhost:8080/        # 500: localhost is the web container itself
docker logs web | tail -n 3
```

## Verify

- The data was lost in step A1 and kept in step A2.
- The default bridge could not resolve a name. The user-defined network could.
- The hit counter increased across requests, and Redis had no published port.
- You can explain why `localhost` failed.

## Cleanup

```bash
docker rm -f web redis r1 r2 site cache1 2>/dev/null
docker network rm appnet
docker volume rm redis-data
rm -r ~/devops/site
```
