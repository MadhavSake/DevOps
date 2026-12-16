# Interview questions: Class 17 (Dockerfile and multi-stage builds)

## 🟢 Basic

<details>
<summary>1. What is a Dockerfile?</summary>

A text file with instructions that Docker follows to build an image: base image, files to copy, commands to run, environment, user, and the start command.
</details>

<details>
<summary>2. What is the difference between `CMD` and `ENTRYPOINT`?</summary>

`ENTRYPOINT` is the fixed executable. `CMD` provides the default command or the default arguments, and is easy to override with `docker run image <other>`. They are often combined.
</details>

<details>
<summary>3. What does `EXPOSE` do?</summary>

It documents which port the app listens on. It does not publish the port. Publishing needs `-p`, or a Kubernetes Service.
</details>

<details>
<summary>4. What is a `.dockerignore` file for?</summary>

It excludes files from the build context, so the context is smaller, builds are faster, and secrets and `.git` do not enter the image.
</details>

## 🟡 Practical

<details>
<summary>5. How does the Docker build cache work, and how do you use it?</summary>

Docker reuses a layer if its instruction and inputs are unchanged. When a layer changes, all later layers are rebuilt. Put rarely changing steps first (base image, dependency install) and the frequently changing code last.
</details>

<details>
<summary>6. What is a multi-stage build and why use it?</summary>

You use several `FROM` stages: build in one with full tools, then copy only the result into a small runtime stage. The final image has no compilers or build caches, so it is smaller and has fewer vulnerabilities.
</details>

<details>
<summary>7. Why run as a non-root user in a container?</summary>

If the app is compromised, the attacker gets only the limited rights of that user. Root in a container can do much more, especially with misconfigurations. Kubernetes security policies often require non-root.
</details>

## 🔴 Scenario

<details>
<summary>8. Your image builds take 6 minutes on every small code change. How do you speed it up?</summary>

Reorder the Dockerfile so dependency installation comes before copying the code, add a `.dockerignore`, use a multi-stage build, and enable BuildKit cache mounts or a registry cache in CI. Measure each stage, then optimize the slowest.

**Interviewer looks for:** layer order and caching.
</details>

<details>
<summary>9. A developer added `COPY .env .` and then `RUN rm .env`. Is the secret safe?</summary>

No. The first layer still contains the file and anyone with the image can extract it. Rotate the secret, remove it from the Dockerfile, use `.dockerignore`, and inject secrets at runtime (environment variables, a secrets manager, or BuildKit secret mounts for build-time needs).

**Interviewer looks for:** knowledge that deleting in a later layer does not remove the data.
</details>

<details>
<summary>10. `docker stop` takes 10 seconds on your container. Why?</summary>

The app does not handle SIGTERM, often because it runs under a shell (`CMD app` in shell form) or it ignores the signal, so Docker waits for the timeout and sends SIGKILL. Use the exec form, make sure the app is PID 1 or uses an init (`--init` or tini), and handle SIGTERM for graceful shutdown. This also affects Kubernetes rollouts.

**Interviewer looks for:** signal handling and graceful shutdown.
</details>
