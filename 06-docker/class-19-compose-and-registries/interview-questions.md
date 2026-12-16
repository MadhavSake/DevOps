# Interview questions: Class 19 (Docker Compose and registries)

## 🟢 Basic

<details>
<summary>1. What is Docker Compose?</summary>

A tool that defines a multi-container application (services, networks, volumes, environment) in one YAML file and starts it with one command.
</details>

<details>
<summary>2. What is a container registry?</summary>

A server that stores and distributes container images. Examples: Docker Hub, Amazon ECR, Google Artifact Registry, GitHub Container Registry.
</details>

<details>
<summary>3. What is the difference between `docker compose down` and `down -v`?</summary>

`down` removes containers and networks. `down -v` also removes named volumes, which deletes data.
</details>

<details>
<summary>4. What is Amazon ECR?</summary>

A managed, private container registry in AWS with IAM access control, image scanning, lifecycle policies, and replication.
</details>

## 🟡 Practical

<details>
<summary>5. How does a service in Compose reach another service?</summary>

By its service name. Compose puts the services on a user-defined network with built-in DNS, so the app uses `redis:6379`, not `localhost`.
</details>

<details>
<summary>6. How do you make a service wait until another is ready?</summary>

Add a `healthcheck` to the dependency and use `depends_on` with `condition: service_healthy`. In production also make the app retry its connections.
</details>

<details>
<summary>7. How do you push an image to ECR?</summary>

Create the repository, log in with `aws ecr get-login-password | docker login --username AWS --password-stdin <registry>`, tag the image with the repository URI, and `docker push`.
</details>

## 🔴 Scenario

<details>
<summary>8. How would you tag images in a CI pipeline?</summary>

With the Git commit SHA on every build (unique and traceable) and a semantic version for releases. Avoid `latest` for deployments. Make tags immutable in ECR so a tag always refers to the same image.

**Interviewer looks for:** traceability from a running image back to a commit.
</details>

<details>
<summary>9. Your ECR bill is growing. What do you check?</summary>

Look at the number and size of images, old images that are never used, and untagged images. Add lifecycle policies to expire old images, reduce image size with multi-stage builds, and check cross-region replication and data transfer.

**Interviewer looks for:** cost awareness and lifecycle policies.
</details>

<details>
<summary>10. When would you use Compose in production and when not?</summary>

Compose is fine for local development, CI tests, and very small single-host apps. For several hosts, rolling updates, self-healing, autoscaling, and secrets management use an orchestrator such as Kubernetes (EKS) or ECS.

**Interviewer looks for:** knowing the limits of Compose.
</details>
