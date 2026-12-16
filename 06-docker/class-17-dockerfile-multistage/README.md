# Class 17: Dockerfile and Multi-Stage Builds

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 16](../class-16-containers-and-images/README.md)

A Dockerfile is the recipe that builds an image. A good Dockerfile gives a small, fast-to-build, secure image. A bad one gives a large, slow, root-running image. This class shows the difference.

## 1. Main instructions

| Instruction | Meaning |
|-------------|---------|
| `FROM image:tag` | Start from a base image |
| `WORKDIR /app` | Set the working directory |
| `COPY src dst` | Copy files from the build context into the image |
| `RUN cmd` | Run a command at build time (creates a layer) |
| `ENV KEY=value` | Set an environment variable |
| `ARG NAME` | A build-time variable |
| `EXPOSE 8080` | Documents the port. Does not publish it |
| `USER name` | Run as this user |
| `CMD ["..."]` | Default command when the container starts |
| `ENTRYPOINT ["..."]` | The fixed executable. `CMD` gives it default arguments |
| `HEALTHCHECK` | How Docker checks the app is healthy |

Use the **exec form** `["gunicorn", "app:app"]` for `CMD` and `ENTRYPOINT`. It receives signals like SIGTERM correctly.

## 2. Build and run

```bash
docker build -t devops-sample:1.0 .
docker run -d --name app -p 8080:8080 devops-sample:1.0
curl http://localhost:8080/
```

The `.` is the **build context**: the folder Docker can copy from. A `.dockerignore` file keeps `.git`, secrets, and junk out.

## 3. Layers and the build cache

Each instruction makes a layer. Docker reuses a layer from cache if the instruction and its inputs did not change. When one layer changes, **all layers after it are rebuilt**.

Put things that change **rarely** first and things that change **often** last:

```dockerfile
COPY requirements.txt .          # changes rarely
RUN pip install -r requirements.txt   # slow, cached until requirements change
COPY app.py .                    # changes often
```

If you `COPY . .` before `pip install`, every code edit reinstalls every dependency.

## 4. Multi-stage builds

Build tools are needed to build, not to run. Use one stage to build and a second, small stage to run. Copy only the result.

```dockerfile
FROM python:3.12-slim AS builder
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
COPY --from=builder /install /usr/local
COPY app.py .
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
```

For compiled languages the gain is bigger: build with the full toolchain, ship only the binary.

## 5. Small, safe images

| Practice | Why |
|----------|-----|
| Slim or alpine or distroless base | Fewer packages: smaller and fewer CVEs |
| Pin versions (`python:3.12-slim`, `flask==3.0.3`) | Repeatable builds |
| Non-root `USER` | A hacked app does not get root in the container |
| No secrets in the image | Image layers can be read by anyone with the image |
| `--no-cache-dir` for pip, clean apt lists | Smaller layers |
| One process per container | Easy scaling and restarts |
| Logs to stdout and stderr | The platform collects them |
| `HEALTHCHECK` | Orchestrators know when the app is ready |

alpine uses musl instead of glibc. Some Python packages need extra work there, so `-slim` is a safe default.

## 6. CMD vs ENTRYPOINT

- `CMD` is the default command. `docker run image other-command` replaces it.
- `ENTRYPOINT` is the fixed program. `docker run image args` appends arguments.
- Combine them: `ENTRYPOINT ["python"]` and `CMD ["app.py"]`.

## Real projects

- Every service in the capstone has a Dockerfile like this one
- CI builds the image on each commit and tags it with the Git SHA
- Kubernetes restarts containers that fail the health check
- Smaller images pull faster, so pods start faster and nodes use less disk

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `COPY . .` before installing dependencies | Copy `requirements.txt` first |
| `FROM python:latest` | Pin a version |
| Running as root | Add a user and `USER` |
| Secrets in `ENV` or `COPY` | Inject at runtime (environment, secret store) |
| Huge build context | Add a `.dockerignore` |
| Shell form `CMD python app.py` | Use exec form so signals reach the app |
| Using the Flask dev server in the image | Use gunicorn (or another production server) |

## Recap

- Order instructions from least to most changing, to use the cache.
- Multi-stage builds ship only what runs.
- Slim base, pinned versions, non-root user, health check, no secrets.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
