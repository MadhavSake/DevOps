# POC 19: Compose a stack and push an image to a registry

**Goal:** Run the sample app with Redis using Compose, then push the image to a local registry (free) and to Amazon ECR (AWS).
**Time:** 30 min
**Track:** Parts A and B are local and free. Part C is the AWS track and can cost cents. Run the cleanup.

Files: [compose.yaml](compose.yaml) and [ecr-lifecycle.json](ecr-lifecycle.json). The compose file builds from `06-docker/sample-app` (two folders up).

## Part A: Compose

```bash
cd 06-docker/class-19-compose-and-registries/poc
docker compose config | head -n 30          # check the merged file
docker compose up -d --build
docker compose ps
```

Expected: `web` and `redis` running, and `redis` shown as `healthy`.

```bash
curl -s localhost:8080/
curl -s localhost:8080/
curl -s localhost:8080/health
docker compose logs --tail 5 web
```

Expected: `"hits"` counts 1 then 2.

Data survives a restart, but not `down -v`:

```bash
docker compose restart
curl -s localhost:8080/                     # hits continues from 3 if Redis saved it
docker compose down                         # removes containers, keeps the volume
docker compose up -d
curl -s localhost:8080/
docker compose down -v                      # removes the volume too: data is gone
```

Set an environment value through the shell and see it in the response:

```bash
APP_VERSION=2.0 docker compose up -d
curl -s localhost:8080/ | grep -o '"version":"[^"]*"'
docker compose down -v
```

## Part B: a local registry (free)

```bash
docker run -d -p 5000:5000 --name registry registry:2
docker tag devops-sample:1.0 localhost:5000/devops-sample:1.0
docker push localhost:5000/devops-sample:1.0
curl -s localhost:5000/v2/_catalog
curl -s localhost:5000/v2/devops-sample/tags/list
docker rmi localhost:5000/devops-sample:1.0 devops-sample:1.0
docker pull localhost:5000/devops-sample:1.0
```

Expected: the catalog lists `devops-sample`, the tag list shows `1.0`, and the pull works.

## Part C: Amazon ECR (AWS track, small cost)

Set your own region first and check which identity you use. It must not be the root user.

```bash
export AWS_REGION=<your-region>
aws sts get-caller-identity
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGISTRY=$ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
echo $REGISTRY
```

Create the repository with scanning and immutable tags, and add a lifecycle policy:

```bash
aws ecr create-repository --repository-name devops-sample \
  --image-scanning-configuration scanOnPush=true \
  --image-tag-mutability IMMUTABLE --region $AWS_REGION

aws ecr put-lifecycle-policy --repository-name devops-sample \
  --lifecycle-policy-text file://ecr-lifecycle.json --region $AWS_REGION
```

Log in, tag, and push:

```bash
aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $REGISTRY
docker tag devops-sample:1.0 $REGISTRY/devops-sample:1.0
docker push $REGISTRY/devops-sample:1.0
aws ecr describe-images --repository-name devops-sample --region $AWS_REGION \
  --query 'imageDetails[].{tags:imageTags,sizeMB:imageSizeInBytes}' --output table
```

Read the scan result (it can take a minute):

```bash
aws ecr describe-image-scan-findings --repository-name devops-sample \
  --image-id imageTag=1.0 --region $AWS_REGION \
  --query 'imageScanFindings.findingSeverityCounts'
```

Try to overwrite the tag with a **different** image and read the error. (Pushing the identical image again just succeeds.)

```bash
echo "# change" >> ../../sample-app/app.py
docker build -t $REGISTRY/devops-sample:1.0 ../../sample-app
docker push $REGISTRY/devops-sample:1.0     # fails: ImageTagAlreadyExistsException (immutable tags)
sed -i '$ d' ../../sample-app/app.py        # undo the change
```

Pull it back on a clean machine state:

```bash
docker rmi $REGISTRY/devops-sample:1.0
docker pull $REGISTRY/devops-sample:1.0
```

## Verify

- Compose started two services and `redis` was `healthy`.
- `hits` increased and reset after `down -v`.
- The local registry catalog listed your image.
- ECR shows the image, the scan counts, and the immutable-tag refusal.

## Cleanup

```bash
docker compose down -v
docker rm -f registry
aws ecr delete-repository --repository-name devops-sample --force --region $AWS_REGION
docker logout $REGISTRY
```

Do not leave the ECR repository around. It only costs cents, but cleanup is a habit to build.
