# Solutions: Class 19

**1.** It prints the final, merged configuration with variables resolved, and it reports errors. Use it to check what Compose will actually run.

**2.**
```bash
docker compose up -d
docker compose logs -f
docker compose exec redis redis-cli get hits
```

**3.** `down` removes containers and the network but keeps named volumes. `down -v` also deletes the volumes, so data is lost.

**4.** `aws ecr get-login-password --region R | docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.R.amazonaws.com`. The login token is valid for 12 hours.

**5.** Add:
```yaml
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: devpass
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 3s
      retries: 10
```
Add `pgdata:` under `volumes`, and under `web`: `depends_on: db: condition: service_healthy`. No `ports:` for `db`.

**6.** Create `.env` with `APP_VERSION=3.0`, run `docker compose config | grep APP_VERSION`, and add `.env` to `.gitignore`.

**7.** Add `restart: unless-stopped`. After `docker compose exec redis pkill redis-server`, `docker compose ps` shows Redis restarted.

**8.**
```bash
SHA=$(git rev-parse --short HEAD)
docker tag devops-sample:1.0 localhost:5000/devops-sample:1.0.1
docker tag devops-sample:1.0 localhost:5000/devops-sample:sha-$SHA
docker push localhost:5000/devops-sample:1.0.1 && docker push localhost:5000/devops-sample:sha-$SHA
```
The version is easy to read. The SHA ties the image to the exact commit.

**9.** `compose.override.yaml`:
```yaml
services:
  web:
    volumes:
      - ../../sample-app:/app
```
`docker compose up` reads both files and merges them. `docker compose config` shows the result.

**10.** Without the health condition, the first request can reach `web` before Redis accepts connections. Fix 1: `depends_on` with `condition: service_healthy`. Fix 2: in the app, retry the connection a few times with a short delay, because dependencies can restart at any time in production.

**11.** (1) The login expired (12 hours): run `get-login-password` again. (2) The registry host is wrong: print `$REGISTRY` and compare with the image name. (3) The region differs between login and push: use the same `--region`. Also check that the IAM identity has ECR push permissions.

**12.**
```json
{"rules":[
 {"rulePriority":1,"description":"Keep last 10 release images","selection":{"tagStatus":"tagged","tagPrefixList":["release-"],"countType":"imageCountMoreThan","countNumber":10},"action":{"type":"expire"}},
 {"rulePriority":2,"description":"Delete untagged after 1 day","selection":{"tagStatus":"untagged","countType":"sinceImagePushed","countUnit":"days","countNumber":1},"action":{"type":"expire"}}
]}
```
Fewer stored images means a lower storage bill.

**13.** `latest` is a moving tag. Someone pushed a new image under the same tag, so the pull gave a different image. Use version and SHA tags, make ECR tags immutable, and deploy by version or digest.
