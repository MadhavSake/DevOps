# POC 17: Build a bad image and a good image, then compare

**Goal:** Build the sample app twice, see the size, cache, and security differences, and run it as a non-root user.
**Time:** 30 min
**Track:** Local (Docker Desktop). Cost: free.

Work in the sample app folder of this repo:

```bash
cd 06-docker/sample-app
ls
```

You should see `app.py`, `requirements.txt`, `Dockerfile`, `Dockerfile.bad`, and `.dockerignore`.

## Part A: build both images

```bash
docker build -f Dockerfile.bad -t devops-sample:bad .
docker build -t devops-sample:1.0 .
docker images devops-sample
```

Expected: the `bad` image is several times bigger (roughly 1 GB vs 150 MB, depending on versions).

Write down both sizes.

## Part B: compare layers

```bash
docker history devops-sample:bad | head -n 8
docker history devops-sample:1.0 | head -n 8
```

Find the layer that installs the dependencies in each image and its size.

## Part C: the build cache

1. Build the good image again without changes:

   ```bash
   docker build -t devops-sample:1.0 .
   ```

   Expected: every step says `CACHED`, and the build takes a second.

2. Change only the code, then rebuild:

   ```bash
   echo "# edit" >> app.py
   docker build -t devops-sample:1.0 .
   ```

   Expected: the `pip install` step is `CACHED`. Only the `COPY app.py` step and later are rebuilt.

3. Do the same to the bad image:

   ```bash
   docker build -f Dockerfile.bad -t devops-sample:bad .
   ```

   Expected: `pip install` runs again, because `COPY . .` came before it.

4. Remove the extra line:

   ```bash
   sed -i '$ d' app.py          # deletes the last line
   git diff --stat app.py       # should show no change
   ```

## Part D: run and check security

```bash
docker run -d --name good -p 8080:8080 -e APP_VERSION=1.0 devops-sample:1.0
curl -s localhost:8080/
curl -s localhost:8080/health
docker exec good id
docker run -d --name bad -p 8081:8080 devops-sample:bad
docker exec bad id
docker ps --format "table {{.Names}}\t{{.Status}}"
```

Expected:
- the good container runs as `uid=10001(appuser)`, the bad one as `uid=0(root)`
- after about 30 seconds the good container shows `(healthy)`, because of the `HEALTHCHECK`

## Part E: check the context

```bash
docker build -f Dockerfile.bad -t devops-sample:ctx --progress=plain . 2>&1 | grep -i "transferring context"
echo "SECRET=abc" > .env
docker build -f Dockerfile.bad -t devops-sample:leak .
docker run --rm devops-sample:leak ls -a /app
rm .env
```

Notice that `.env` is **not** in `/app`, because `.dockerignore` excludes it. Remove `.env` from `.dockerignore` temporarily and repeat to see the leak, then put the line back.

## Verify

- You can state the size difference between `bad` and `1.0`.
- Editing `app.py` rebuilt `pip install` only for the bad image.
- `docker exec good id` shows a non-root user.
- `.env` never appeared inside the image.

## Cleanup

```bash
docker rm -f good bad
docker rmi devops-sample:bad devops-sample:ctx devops-sample:leak 2>/dev/null
rm -f .env
git checkout -- app.py 2>/dev/null || true
```

Keep `devops-sample:1.0` for the next classes.
