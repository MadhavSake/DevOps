# Class 19: Docker Compose and Registries (ECR)

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 16 to 18

Real apps have several containers: a web app, a database, a cache. Compose describes them in one file. A registry stores the images so CI, servers, and Kubernetes can pull them.

## 1. Docker Compose

A `compose.yaml` file defines services, networks, and volumes. One command starts everything.

```yaml
services:
  web:
    build: ./sample-app
    ports:
      - "8080:8080"
    environment:
      REDIS_HOST: redis
      APP_VERSION: "1.0"
    depends_on:
      redis:
        condition: service_healthy

  redis:
    image: redis:7-alpine
    volumes:
      - redis-data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

volumes:
  redis-data:
```

Compose creates a user-defined network for you, so `web` reaches Redis at the host name `redis`.

| Command | Use |
|---------|-----|
| `docker compose up -d --build` | Build and start in the background |
| `docker compose ps` | Status of the services |
| `docker compose logs -f web` | Follow one service's logs |
| `docker compose exec web sh` | Shell in a service |
| `docker compose config` | Show the final merged file (good for debugging) |
| `docker compose down` | Stop and remove containers and the network. Keeps volumes |
| `docker compose down -v` | Also deletes volumes (data is lost) |

## 2. Configuration without hardcoding

- `environment:` sets variables in the file.
- `env_file: .env` loads variables from a file. Keep `.env` out of Git.
- `${VAR:-default}` reads a value from your shell or `.env` file.
- Never commit passwords. For real secrets use a secrets manager (AWS Secrets Manager, Week 12).

## 3. depends_on and health

`depends_on` alone only controls start order. Use `condition: service_healthy` with a `healthcheck` to wait until a service is **ready**, not just started.

## 4. What Compose is and is not

Compose is excellent for local development, tests, and small single-host setups. For many servers, rolling updates, and self-healing you use Kubernetes (Weeks 5 to 6 and 10). The ideas (services, networks, volumes, env, health checks) carry over directly.

## 5. Registries

A registry stores and serves images.

| Registry | Notes |
|----------|-------|
| Docker Hub | Public images, rate limits for anonymous pulls |
| **Amazon ECR** | Private registry in your AWS account, IAM-controlled |
| Google Artifact Registry, Azure ACR, GitHub Container Registry | Same idea on other platforms |

Image name: `ACCOUNT.dkr.ecr.REGION.amazonaws.com/devops-sample:1.0`

Push flow:

```
docker build  ->  docker tag  ->  docker login  ->  docker push  ->  (later) docker pull / Kubernetes pulls
```

## 6. Amazon ECR essentials

```bash
AWS_REGION=<your-region>
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGISTRY=$ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com

aws ecr create-repository --repository-name devops-sample \
  --image-scanning-configuration scanOnPush=true \
  --image-tag-mutability IMMUTABLE --region $AWS_REGION

aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $REGISTRY
docker tag devops-sample:1.0 $REGISTRY/devops-sample:1.0
docker push $REGISTRY/devops-sample:1.0
```

| Feature | Why it matters |
|---------|----------------|
| `scanOnPush` | ECR scans new images for known vulnerabilities |
| Immutable tags | A tag like `1.0` cannot be overwritten, so a version always means the same image |
| Lifecycle policy | Deletes old images automatically to control cost |
| IAM permissions | Who can push and who can pull (least privilege) |
| Cost | You pay for storage (about 0.10 USD per GB per month) and data transfer out. Small images cost cents |

## 7. Tagging strategy

- Tag with a **version** (`1.0.3`) and the **Git commit SHA** (`sha-3f2a1c9`).
- Do not rely on `latest`.
- In CI (Week 11) the pipeline builds, tags with the SHA, scans, pushes, and updates the deployment.

## 8. A local registry (free)

```bash
docker run -d -p 5000:5000 --name registry registry:2
docker tag devops-sample:1.0 localhost:5000/devops-sample:1.0
docker push localhost:5000/devops-sample:1.0
curl -s localhost:5000/v2/_catalog
```

## Real projects

- Compose files are the fastest way to run a stack locally and in CI tests
- Every pipeline ends with an image in a registry
- Kubernetes nodes pull from ECR using IAM
- Lifecycle rules and scanning keep registries clean and safe

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `depends_on` without a health check | Add `condition: service_healthy` |
| Committing `.env` with secrets | Gitignore it. Use a secrets manager |
| `docker compose down -v` out of habit | It deletes data. Use `down` |
| Pushing to ECR without logging in (or with an expired token) | Log in again. The token lasts 12 hours |
| `latest` tags in a registry | Use version and SHA tags, immutable if possible |
| No lifecycle policy | Old images pile up and cost money |
| Wrong region or account in the image name | Print `$REGISTRY` and check it |

## Recap

- Compose describes services, networks, and volumes in one file.
- A registry stores images. ECR is the private registry on AWS.
- Tag with version and SHA, scan on push, and clean up with a lifecycle policy.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
