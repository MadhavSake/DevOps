# Interview questions: Class 16 (Containers and images)

## 🟢 Basic

<details>
<summary>1. What is the difference between an image and a container?</summary>

An image is a read-only template made of layers. A container is a running (or stopped) instance of an image with a thin writable layer on top.
</details>

<details>
<summary>2. How is a container different from a virtual machine?</summary>

A VM runs a full guest OS and kernel on virtualized hardware. A container is an isolated process that shares the host kernel, so it is smaller and starts faster, but isolation is weaker.
</details>

<details>
<summary>3. What do namespaces and cgroups do?</summary>

Namespaces give a process its own view of the system (processes, network, mounts). cgroups limit the resources it can use (CPU, memory).
</details>

<details>
<summary>4. What does `docker run -p 8080:80` mean?</summary>

It publishes container port 80 on host port 8080, so traffic to the host's 8080 reaches the container.
</details>

## 🟡 Practical

<details>
<summary>5. Why avoid the `latest` tag?</summary>

`latest` is only a label and changes over time, so two builds can pull different images. Use a pinned version tag, or a digest, for repeatable deployments.
</details>

<details>
<summary>6. How do you debug a container that keeps exiting?</summary>

`docker ps -a` for the status and exit code, `docker logs <name>` for the output, and `docker inspect` for details. Exit code 137 means SIGKILL (often out of memory), 1 is a general error, and 0 means the main process finished normally.
</details>

<details>
<summary>7. What is the difference between `docker stop` and `docker rm`?</summary>

`stop` sends SIGTERM, then SIGKILL after a timeout, and keeps the container. `rm` deletes a stopped container and its writable layer.
</details>

## 🔴 Scenario

<details>
<summary>8. A container is killed with exit code 137. What happened and what do you do?</summary>

The process received SIGKILL, most often from the kernel's out-of-memory killer because it passed its memory limit. Check `docker inspect` (`OOMKilled`), memory usage with `docker stats`, and the app for leaks. Fix the leak or raise the limit with a reason, and add monitoring. The same code appears in Kubernetes as `OOMKilled`.

**Interviewer looks for:** knowing 137 and linking it to memory limits.
</details>

<details>
<summary>9. A teammate logs into a running container and edits a config file to fix production. Is that fine?</summary>

No. The change is lost when the container is replaced and nobody can see it in Git. Change the config in the repo, rebuild the image or update the mounted config, and redeploy. Containers should be treated as disposable.

**Interviewer looks for:** immutable infrastructure thinking.
</details>

<details>
<summary>10. Where should an application store its data when it runs in a container?</summary>

Not in the container's writable layer, because it disappears with the container. Use volumes for local persistent data, or better, an external service such as a managed database or S3. Logs should go to stdout so the platform collects them.

**Interviewer looks for:** stateless containers.
</details>
