"""Builds the five Week 4 (Docker) slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs_docker  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)
LEFT = PP_ALIGN.LEFT


# ------------------------------------------------------------- diagrams
def diagram_vm_container(d):
    s = d.canvas("Virtual machine vs container")
    d.label(s, 0.9, 1.5, 5.4, 0.4, "Virtual machines", 22, NAVY, True)
    d.label(s, 7.0, 1.5, 5.4, 0.4, "Containers", 22, NAVY, True)
    # VM stacks
    for col, x in enumerate([0.9, 3.65]):
        d.box(s, x, 2.0, 2.45, 0.7, "App + libs", BLUE, size=16)
        d.box(s, x, 2.75, 2.45, 0.7, "Guest OS", NAVY, size=16)
    d.box(s, 0.9, 3.55, 5.2, 0.7, "Hypervisor", MUTED, size=18)
    d.box(s, 0.9, 4.3, 5.2, 0.7, "Host OS + hardware", NAVY, size=18)
    # container stacks
    for x in [7.0, 8.75, 10.5]:
        d.box(s, x, 2.0, 1.65, 1.45, "App\n+ libs", BLUE, size=16)
    d.box(s, 7.0, 3.55, 5.15, 0.7, "Container runtime (Docker)", MUTED, size=18)
    d.box(s, 7.0, 4.3, 5.15, 0.7, "Host OS (shared kernel) + hardware", NAVY, size=18)
    d.label(s, 0.9, 5.3, 5.2, 0.8, "GBs, minutes to start,\nstrong isolation", 18, TEXT)
    d.label(s, 7.0, 5.3, 5.2, 0.8, "MBs, seconds to start,\nprocess-level isolation", 18, TEXT)


def diagram_layers(d):
    s = d.canvas("An image is a stack of read-only layers")
    layers = [("Container: thin writable layer", ORANGE), ("COPY app.py", BLUE), ("RUN pip install", BLUE),
              ("COPY requirements.txt", BLUE), ("python:3.12-slim (base layers)", NAVY)]
    for i, (name, color) in enumerate(layers):
        d.box(s, 1.2, 1.7 + i * 0.85, 5.8, 0.72, name, color, size=18)
    d.label(s, 7.4, 1.8, 5.2, 0.8, "Image layers are read-only\nand shared by all containers", 20, TEXT, align=LEFT)
    d.label(s, 7.4, 3.0, 5.2, 1.0, "Each container adds only a thin\nwritable layer on top\n(copy-on-write)", 20, TEXT, align=LEFT)
    d.label(s, 7.4, 4.5, 5.2, 0.9, "Remove the container and its\nwritable layer is gone", 20, RED, True, align=LEFT)


def diagram_multistage(d):
    s = d.canvas("Multi-stage build")
    d.box(s, 0.9, 1.7, 5.2, 3.2, "", PANEL, shape=MSO_SHAPE.RECTANGLE, line=BLUE)
    d.label(s, 1.0, 1.75, 5.0, 0.4, "Stage 1: builder", 20, BLUE, True)
    d.box(s, 1.3, 2.3, 4.4, 0.7, "full image + pip, compilers", NAVY, size=16)
    d.box(s, 1.3, 3.15, 4.4, 0.7, "pip install -r requirements.txt", BLUE, size=16)
    d.box(s, 1.3, 4.0, 4.4, 0.7, "result: /install", GREEN, size=16)
    d.box(s, 7.2, 1.7, 5.2, 3.2, "", PANEL, shape=MSO_SHAPE.RECTANGLE, line=GREEN)
    d.label(s, 7.3, 1.75, 5.0, 0.4, "Stage 2: runtime (this ships)", 20, GREEN, True)
    d.box(s, 7.6, 2.3, 4.4, 0.7, "python:3.12-slim", NAVY, size=16)
    d.box(s, 7.6, 3.15, 4.4, 0.7, "COPY --from=builder /install", GREEN, size=16)
    d.box(s, 7.6, 4.0, 4.4, 0.7, "app.py, non-root user", BLUE, size=16)
    d.arrow(s, 6.1, 4.35, 7.6, 3.5, GREEN, 4)
    d.label(s, 0.9, 5.3, 11.5, 0.9, "Build tools stay in stage 1. The final image holds only what runs.\n"
            "Smaller image, fewer CVEs, faster pulls.", 20, TEXT)


def diagram_compose(d):
    s = d.canvas("Compose: one file, one network")
    d.box(s, 0.9, 1.6, 8.2, 4.4, "", PANEL, shape=MSO_SHAPE.RECTANGLE, line=BLUE)
    d.label(s, 1.0, 1.65, 4.0, 0.4, "network created by Compose", 16, BLUE, True, align=LEFT)
    d.box(s, 1.4, 2.5, 3.0, 1.3, "web\n(sample-app)", BLUE, size=22)
    d.box(s, 5.6, 2.5, 3.0, 1.3, "redis", NAVY, size=22)
    d.arrow(s, 4.4, 3.15, 5.6, 3.15, GREEN, 4)
    d.label(s, 4.1, 2.6, 1.8, 0.4, "redis:6379", 16, GREEN, True)
    d.box(s, 5.6, 4.6, 3.0, 0.9, "volume redis-data", ORANGE, size=18)
    d.arrow(s, 7.1, 3.8, 7.1, 4.6, MUTED, 3)
    d.box(s, 10.0, 2.5, 2.7, 1.3, "Your browser\n:8080", GREEN, size=20)
    d.arrow(s, 10.0, 3.15, 9.1, 3.15, MUTED, 3)
    d.label(s, 9.1, 2.65, 1.0, 0.4, "-p", 16, MUTED, True)
    d.label(s, 0.9, 6.2, 11.8, 0.5, "Only web is published to the host. Redis is reachable only by name inside the network.", 18)


def diagram_registry(d):
    s = d.canvas("From code to a running image")
    steps = [("docker build", BLUE), ("docker tag", BLUE), ("docker login", NAVY), ("docker push", NAVY),
             ("Registry\n(ECR)", GREEN)]
    w, gap = 2.0, 0.4
    x = 0.8
    for i, (name, color) in enumerate(steps):
        d.box(s, x, 2.1, w, 1.2, name, color, size=20)
        if i < 4:
            d.arrow(s, x + w, 2.7, x + w + gap, 2.7, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 3.6, 11.8, 0.5, "Later: Kubernetes nodes and servers pull the image from the registry", 20, NAVY, True)
    d.label(s, 0.8, 4.4, 11.8, 1.8, "Tag with a version (1.0.3) and the Git SHA (sha-3f2a1c9)\n"
            "Turn on scan on push and immutable tags\nAdd a lifecycle policy to remove old images", 20, TEXT)


def diagram_trivy(d):
    s = d.canvas("Where scanning fits in the pipeline")
    steps = [("Commit", BLUE), ("Build image", BLUE), ("Trivy scan", ORANGE), ("Push to\nregistry", NAVY), ("Deploy", GREEN)]
    w, gap = 2.0, 0.4
    x = 0.8
    for i, (name, color) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.2, name, color, size=20)
        if i < 4:
            d.arrow(s, x + w, 2.6, x + w + gap, 2.6, MUTED, 3)
        x += w + gap
    d.arrow(s, 6.0, 3.2, 6.0, 4.1, RED, 4)
    d.box(s, 4.2, 4.1, 3.6, 0.9, "CRITICAL with a fix?\nexit code 1: stop", RED, size=18)
    d.label(s, 0.8, 5.3, 11.8, 1.2, "Only images that pass the gate reach the registry.\n"
            "The registry scans again on push (ECR scanOnPush).", 20, TEXT)


# --------------------------------------------------------------------- 16
def class16():
    d = Deck("Class 16: Containers and images")
    d.title_slide("Containers and Images", "Package an app so it runs the same everywhere",
                  "Class 16  |  Week 4 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain containers vs virtual machines",
        "Explain images, layers, and tags",
        "Run, inspect, and stop containers",
        "Publish ports and set resource limits",
    ])
    diagram_vm_container(d)
    d.bullets("Namespaces and cgroups", [
        "A container is a normal Linux process with limits",
        "Namespaces: its own process list, network, and filesystem view",
        "cgroups: limits on CPU and memory",
        "It shares the host kernel, so it starts in seconds",
    ], size=24)
    diagram_layers(d)
    d.table("Image names and tags", ["Part", "Example", "Note"], [
        ["registry / repo", "docker.io/library/nginx", "Where the image lives"],
        ["tag", "1.27", "A label. latest is just a tag"],
        ["digest", "nginx@sha256:...", "Exactly one image"],
    ], [0.25, 0.4, 0.35], size=20)
    d.table("Everyday commands", ["Command", "Use"], [
        ["docker run -d --name web -p 8080:80 nginx", "Run detached, named, publish a port"],
        ["docker run --rm -it ubuntu:24.04 bash", "Interactive, removed on exit"],
        ["docker ps / ps -a", "Running / all containers"],
        ["docker logs -f web", "Follow logs"],
        ["docker exec -it web sh", "Shell in a running container"],
        ["docker stop web && docker rm web", "Stop, then remove"],
        ["docker stats / history / inspect", "Usage / layers / details"],
    ], [0.52, 0.48], size=17)
    d.code("Ports and limits", """
docker run -d --name web -p 8080:80 nginx:1.27
curl http://localhost:8080                    # host 8080 -> container 80

docker run -d --memory 64m --cpus 0.5 alpine sleep 600
docker stats --no-stream
""", "-p host:container publishes a port. Without it, only the host network can reach it.", size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["latest in production", "Pin a version tag or a digest"],
        ["Data inside a container", "Use volumes (Class 18)"],
        ["Forgot -p", "The container runs but is unreachable"],
        ["ssh into a container to patch it", "Rebuild the image and replace the container"],
        ["Running as root", "Use a non-root user (Class 17)"],
    ], [0.45, 0.55], size=20)
    d.code("POC: run and inspect", """
docker run -d --name web -p 8080:80 nginx:1.27
curl -s localhost:8080 | head -n 5
docker logs web | tail -n 3
docker exec -it web sh -c "ls /usr/share/nginx/html"
docker run --rm alpine sh -c 'echo hi > /tmp/n && cat /tmp/n'   # gone next run
docker run --rm --memory 20m python:3.12-slim python -c "x=' '*200_000_000"; echo $?   # 137
docker history nginx:1.27 | head -n 6
""", size=17)
    interview(d, [
        ["Image vs container?", "Image is a read-only template of layers. A container is a running instance with a thin writable layer"],
        ["Container vs VM?", "A container shares the host kernel: smaller and faster. A VM has its own OS: stronger isolation"],
        ["Exit code 137?", "SIGKILL, often the out-of-memory killer after the memory limit"],
    ])
    d.bullets("Recap", [
        "A container is an isolated process. An image is its read-only template",
        "Pin tags. Containers are disposable. Data goes in volumes",
        "run, ps, logs, exec, stop, rm are the daily commands",
        "Next class: write a Dockerfile",
    ])
    return d.save(out("06-docker/class-16-containers-and-images/slides/class-16-containers-and-images.pptx"))


# --------------------------------------------------------------------- 17
def class17():
    d = Deck("Class 17: Dockerfile and multi-stage builds")
    d.title_slide("Dockerfile and Multi-Stage Builds", "Small, fast, safe images",
                  "Class 17  |  Week 4 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Write a Dockerfile with the main instructions",
        "Use the build cache by ordering layers",
        "Use a multi-stage build",
        "Run as a non-root user with a health check",
    ])
    d.table("Main instructions", ["Instruction", "Meaning"], [
        ["FROM image:tag", "Start from a base image"],
        ["WORKDIR, COPY, RUN", "Set folder, copy files, run a build command"],
        ["ENV, ARG", "Runtime variable, build-time variable"],
        ["EXPOSE 8080", "Documents the port. Does not publish it"],
        ["USER name", "Run as this user"],
        ["CMD / ENTRYPOINT", "Default command / fixed executable (use exec form)"],
        ["HEALTHCHECK", "How Docker checks the app is healthy"],
    ], [0.35, 0.65], size=18)
    d.picture("The build cache (animated)",
              gif_path("06-docker/class-17-dockerfile-multistage", "cache.gif"),
              "Press F5 (slideshow) to play. A changed layer rebuilds every layer after it.")
    d.code("Order matters", """
COPY requirements.txt .                  # changes rarely
RUN pip install -r requirements.txt      # slow, cached until requirements change
COPY app.py .                            # changes often, so last
""", "If COPY . . comes first, every code edit reinstalls every dependency.", size=22)
    diagram_multistage(d)
    d.code("The sample app Dockerfile", """
FROM python:3.12-slim AS builder
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
RUN useradd --create-home --uid 10001 appuser
COPY --from=builder /install /usr/local
COPY app.py .
USER appuser
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
""", size=17)
    d.table("Small and safe images", ["Practice", "Why"], [
        ["Slim or distroless base", "Fewer packages: smaller, fewer CVEs"],
        ["Pin versions", "Repeatable builds"],
        ["Non-root USER", "A hacked app does not get root"],
        ["No secrets in the image", "Layers can be read by anyone with the image"],
        ["One process, logs to stdout", "Easy scaling, platform collects logs"],
        ["Exec-form CMD", "SIGTERM reaches the app, so stop is fast"],
    ], [0.4, 0.6], size=19)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["COPY . . before pip install", "Copy requirements.txt first"],
        ["FROM python:latest", "Pin a version"],
        ["Running as root", "Add a user and USER"],
        ["Secrets in ENV or COPY", "Inject at runtime"],
        ["No .dockerignore", "Exclude .git, .env, keys, junk"],
        ["Flask dev server in the image", "Use gunicorn"],
    ], [0.45, 0.55], size=19)
    d.code("POC: bad vs good image", """
cd 06-docker/sample-app
docker build -f Dockerfile.bad -t devops-sample:bad .
docker build -t devops-sample:1.0 .
docker images devops-sample                 # compare sizes

echo "# edit" >> app.py
docker build -t devops-sample:1.0 .         # pip install is CACHED
docker run -d --name good -p 8080:8080 devops-sample:1.0
docker exec good id                         # uid=10001(appuser), not root
""", size=17)
    interview(d, [
        ["How does the build cache work?", "Unchanged layers are reused. A changed layer rebuilds all later ones, so put stable steps first"],
        ["Why multi-stage builds?", "Build tools stay in the builder stage. The final image is smaller and has fewer vulnerabilities"],
        ["COPY .env then RUN rm .env. Safe?", "No. The earlier layer still contains the file. Rotate the secret, use .dockerignore"],
    ])
    d.bullets("Recap", [
        "Order steps from least to most changing to use the cache",
        "Multi-stage builds ship only what runs",
        "Slim base, pinned versions, non-root, health check, no secrets",
        "Next class: volumes and networks",
    ])
    return d.save(out("06-docker/class-17-dockerfile-multistage/slides/class-17-dockerfile-multistage.pptx"))


# --------------------------------------------------------------------- 18
def class18():
    d = Deck("Class 18: Volumes and networks")
    d.title_slide("Volumes and Networks", "Keep data, connect containers by name",
                  "Class 18  |  Week 4 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Keep data with named volumes and bind mounts",
        "Understand Docker network types",
        "Reach another container by name",
        "Run the sample app against Redis",
    ])
    d.picture("Data inside a container vs in a volume (animated)",
              gif_path("06-docker/class-18-volumes-and-networks", "volume.gif"),
              "Press F5 (slideshow) to play. Containers are disposable. Volumes are not.")
    d.table("Where data can live", ["Type", "What it is", "Use for"], [
        ["Named volume", "Managed by Docker (-v data:/path)", "Databases, data that must persist"],
        ["Bind mount", "A host folder (-v $(pwd):/path)", "Development, config files"],
        ["tmpfs", "Memory only", "Temporary or sensitive data"],
    ], [0.22, 0.4, 0.38], size=20)
    d.code("Volumes in practice", """
docker volume create redis-data
docker run -d --name r2 -v redis-data:/data redis:7-alpine
docker rm -f r2                       # container gone, volume stays
docker run -d --name r2 -v redis-data:/data redis:7-alpine   # data is back

docker run -d -v ~/site:/usr/share/nginx/html:ro nginx:1.27   # read-only bind mount
""", size=18)
    d.table("Network drivers", ["Driver", "What it does"], [
        ["bridge (default)", "Containers on one host. No name resolution on the default bridge"],
        ["user-defined bridge", "Same, plus DNS by container name"],
        ["host", "Uses the host network directly"],
        ["none", "No network"],
    ], [0.3, 0.7], size=20)
    d.code("Names on a user-defined network", """
docker network create appnet
docker run -d --name redis --network appnet redis:7-alpine
docker run --rm --network appnet redis:7-alpine redis-cli -h redis ping    # PONG

docker run -d --name web --network appnet -p 8080:8080 \\
  -e REDIS_HOST=redis devops-sample:1.0
""", "Only web is published. Redis stays internal.", size=18)
    d.bullets("Publishing ports", [
        "-p 8080:80 publishes a container port on the host",
        "Containers on the same network talk on the container port without publishing",
        "Publish only what the outside world needs",
        "A database should almost never be published",
    ], size=24)
    d.table("Docker, Kubernetes, AWS", ["Docker", "Kubernetes", "AWS"], [
        ["Named volume", "PersistentVolume + Claim", "EBS, EFS"],
        ["User-defined network + DNS", "Service + cluster DNS", "VPC networking"],
        ["-p", "NodePort, LoadBalancer, Ingress", "ALB, NLB"],
    ], [0.34, 0.33, 0.33], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Database without a volume", "Data is lost with the container"],
        ["Using localhost for another container", "Use the service name"],
        ["Name lookups on the default bridge", "Create a user-defined network"],
        ["Publishing the database port", "Keep it internal"],
        ["docker volume prune blindly", "It deletes unused volumes and their data"],
    ], [0.45, 0.55], size=20)
    d.code("POC: prove it", """
docker run -d --name r1 redis:7-alpine && docker exec r1 redis-cli set color blue
docker rm -f r1 && docker run -d --name r1 redis:7-alpine
docker exec r1 redis-cli get color                 # (nil): lost

docker network create appnet
docker run -d --name redis --network appnet redis:7-alpine
docker run -d --name web --network appnet -p 8080:8080 -e REDIS_HOST=redis devops-sample:1.0
curl -s localhost:8080/ ; curl -s localhost:8080/        # hits: 1, then 2
""", size=17)
    interview(d, [
        ["Volume vs bind mount?", "A volume is managed by Docker, best for persistent data. A bind mount maps a host path, good for development"],
        ["Why does localhost not reach another container?", "Inside a container localhost is itself. Use the service name on a shared network"],
        ["Uploads vanish after every deploy?", "Make the container stateless. Store files in S3"],
    ])
    d.bullets("Recap", [
        "Containers are disposable. Put data in volumes or external services",
        "User-defined networks give DNS names",
        "Publish only what must be reachable from outside",
        "Next class: Compose and registries",
    ])
    return d.save(out("06-docker/class-18-volumes-and-networks/slides/class-18-volumes-and-networks.pptx"))


# --------------------------------------------------------------------- 19
def class19():
    d = Deck("Class 19: Compose and registries")
    d.title_slide("Docker Compose and Registries", "Run a stack with one command, store images in ECR",
                  "Class 19  |  Week 4 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Describe a multi-container app in a Compose file",
        "Wait for dependencies with health checks",
        "Push an image to a registry (local and Amazon ECR)",
        "Tag images with a version and the Git SHA",
    ])
    d.code("compose.yaml", """
services:
  web:
    build: ./sample-app
    ports: ["8080:8080"]
    environment:
      REDIS_HOST: redis
    depends_on:
      redis:
        condition: service_healthy
  redis:
    image: redis:7-alpine
    volumes: [redis-data:/data]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
volumes:
  redis-data:
""", size=17)
    diagram_compose(d)
    d.table("Compose commands", ["Command", "Use"], [
        ["docker compose up -d --build", "Build and start in the background"],
        ["docker compose ps / logs -f web", "Status / follow one service's logs"],
        ["docker compose exec web sh", "Shell in a service"],
        ["docker compose config", "Show the final merged file"],
        ["docker compose down", "Remove containers and network. Keeps volumes"],
        ["docker compose down -v", "Also deletes volumes (data lost)"],
    ], [0.45, 0.55], size=19)
    d.bullets("Configuration and readiness", [
        "environment: and env_file: .env set values. Keep .env out of Git",
        "depends_on alone only controls start order",
        "Use healthcheck + condition: service_healthy to wait for readiness",
        "Compose is great for local, CI tests, and tiny setups",
        "For many hosts and self-healing, use Kubernetes",
    ], size=22)
    diagram_registry(d)
    d.code("Amazon ECR: create and push", """
REGISTRY=$(aws sts get-caller-identity --query Account --output text).dkr.ecr.$AWS_REGION.amazonaws.com

aws ecr create-repository --repository-name devops-sample \\
  --image-scanning-configuration scanOnPush=true --image-tag-mutability IMMUTABLE

aws ecr get-login-password | docker login --username AWS --password-stdin $REGISTRY
docker tag devops-sample:1.0 $REGISTRY/devops-sample:1.0
docker push $REGISTRY/devops-sample:1.0
""", size=17)
    d.table("ECR features", ["Feature", "Why it matters"], [
        ["scanOnPush", "Scans new images for known CVEs"],
        ["Immutable tags", "1.0 always means the same image"],
        ["Lifecycle policy", "Deletes old images, controls cost"],
        ["IAM", "Who can push and who can pull"],
        ["Cost", "About 0.10 USD per GB per month plus data transfer"],
    ], [0.3, 0.7], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["depends_on without a health check", "Add condition: service_healthy"],
        ["Committing .env", "Gitignore it. Use a secrets manager"],
        ["down -v out of habit", "It deletes data. Use down"],
        ["Expired ECR login (12 hours)", "Run get-login-password again"],
        ["latest tags", "Version + SHA tags, immutable"],
    ], [0.45, 0.55], size=20)
    d.code("POC: stack and registry", """
cd 06-docker/class-19-compose-and-registries/poc
docker compose up -d --build ; curl -s localhost:8080/ ; curl -s localhost:8080/
docker compose down -v

docker run -d -p 5000:5000 --name registry registry:2
docker tag devops-sample:1.0 localhost:5000/devops-sample:1.0
docker push localhost:5000/devops-sample:1.0 ; curl -s localhost:5000/v2/_catalog
""", size=17)
    interview(d, [
        ["How do you make a service wait for another?", "A healthcheck on the dependency and depends_on with condition: service_healthy"],
        ["How would you tag images in CI?", "Git SHA on every build, a semantic version for releases, never rely on latest"],
        ["ECR bill is growing?", "Lifecycle policies, smaller images, delete untagged images, check transfer"],
    ])
    d.bullets("Recap", [
        "Compose describes services, networks, and volumes in one file",
        "A registry stores images. ECR is the private registry on AWS",
        "Tag with version and SHA, scan on push, clean up with a lifecycle policy",
        "Next class: Trivy and Project #1",
    ])
    return d.save(out("06-docker/class-19-compose-and-registries/slides/class-19-compose-and-registries.pptx"))


# --------------------------------------------------------------------- 20
def class20():
    d = Deck("Class 20: Week 4 project and Trivy")
    d.title_slide("Week 4 Project and Trivy", "Containerize an app, scan it, ship it",
                  "Class 20  |  Week 4 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Scan images with Trivy and read the results",
        "Fix findings and gate a pipeline",
        "Deliver Project #1 through pull requests",
    ])
    d.bullets("What is Trivy?", [
        "A free, open-source scanner from Aqua Security",
        "Scans images, filesystems, Git repos, Kubernetes, Terraform, Dockerfiles",
        "Finds known vulnerabilities (CVEs) and misconfigurations",
        "Output: package, CVE, severity, installed version, fixed version",
    ], size=24)
    d.code("Run Trivy through Docker (no install)", """
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \\
  -v "$HOME/.cache/trivy:/root/.cache" \\
  aquasec/trivy:latest image --severity HIGH,CRITICAL --ignore-unfixed \\
  --exit-code 1 devops-sample:1.0

echo $?      # 1 if findings match, 0 if clean
""", size=19)
    d.table("Useful options", ["Option", "Use"], [
        ["--severity HIGH,CRITICAL", "Only serious findings"],
        ["--ignore-unfixed", "Hide findings with no fix yet"],
        ["--exit-code 1", "Fail a CI step on matches"],
        ["--format json -o out.json", "Machine-readable report"],
        ["trivy config .", "Dockerfile, Kubernetes, Terraform misconfigurations"],
        ["trivy fs .", "Project folder and dependency files"],
    ], [0.4, 0.6], size=19)
    diagram_trivy(d)
    d.bullets("Acting on a finding", [
        "1. Severity, and does a fixed version exist?",
        "2. OS layer (base image) or an app dependency?",
        "3. Update the base tag or dependency, rebuild, scan again",
        "4. No fix: is the code reachable? Record an exception with a reason, an owner, and an expiry",
        "5. Rescan often. New CVEs appear for old images every day",
    ], size=22)
    d.table("Project #1 deliverables", ["#", "Deliverable"], [
        ["1", "Sample app with a good Dockerfile and .dockerignore"],
        ["2", "compose.yaml with Redis, health checks, and a volume"],
        ["3", "Trivy scan report plus one fix that lowers findings"],
        ["4", "Image in a registry with version and SHA tags"],
        ["5", "README: build, run, scan, and your measurements"],
        ["6", "One squash-merged PR per part in devops-journey"],
    ], [0.1, 0.9], size=20)
    d.table("What good looks like", ["Check", "Target"], [
        ["Image", "Small, non-root, no CRITICAL findings that have fixes"],
        ["Start", "docker compose up -d --build starts everything"],
        ["Secrets", "None in the image or the repo"],
        ["Evidence", "Measured image size, build time, finding counts"],
    ], [0.2, 0.8], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Scanning once", "Scan every build and on a schedule"],
        ["Failing on every LOW", "Gate on CRITICAL (and fixable HIGH)"],
        ["Blanket ignores", "Specific CVEs with a reason and an expiry"],
        ["A clean scan means secure", "It finds known CVEs only. Also use least privilege and updates"],
    ], [0.4, 0.6], size=21)
    d.code("POC: scan and gate", """
SEVERITY=HIGH,CRITICAL ./scan-image.sh devops-sample:bad ; echo $?    # many findings
SEVERITY=HIGH,CRITICAL ./scan-image.sh devops-sample:1.0 ; echo $?    # far fewer

docker build --pull --no-cache -t devops-sample:1.1 ../../sample-app
SEVERITY=CRITICAL ./scan-image.sh devops-sample:1.1 ; echo $?         # 0 = gate passes
""", size=18)
    interview(d, [
        ["Critical CVE found before release?", "Block, confirm exposure, update base or package, rebuild, rescan. No fix: risk process with approval"],
        ["Scan is clean. Secure?", "No. Only known CVEs were checked. Use least privilege, non-root, network limits, review"],
        ["How do you secure the image supply chain?", "Pinned bases, CI builds, scanning, SBOM, signing, private registry with immutable tags"],
    ])
    d.bullets("Recap and next week", [
        "Trivy finds known CVEs and misconfigurations",
        "Fix by updating base images and dependencies, then rescan",
        "Project #1 joins Weeks 1 to 4 in your portfolio",
        "Week 5: Kubernetes core (kind, Pods, Deployments, Services)",
    ])
    return d.save(out("06-docker/class-20-week4-project-and-trivy/slides/class-20-week4-project-and-trivy.pptx"))


if __name__ == "__main__":
    gifs_docker.cache_gif(gif_path("06-docker/class-17-dockerfile-multistage", "cache.gif"))
    gifs_docker.volume_gif(gif_path("06-docker/class-18-volumes-and-networks", "volume.gif"))
    warnings = []
    for fn in (class16, class17, class18, class19, class20):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)
