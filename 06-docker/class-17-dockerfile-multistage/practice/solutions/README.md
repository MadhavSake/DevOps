# Solutions: Class 17

**1.**
```dockerfile
FROM alpine:3.20
CMD ["echo", "hello"]
```
`docker build -t hello . && docker run --rm hello`

**2.** `COPY` copies files. `ADD` also extracts local tar archives and can download URLs, which hides surprises. Prefer `COPY`, and use `curl` in a `RUN` step if you need to download something.

**3.** `EXPOSE` only documents the port. It does not publish it. Use `-p` (Docker) or a Service (Kubernetes).

**4.** `.git` is large and has history, `.env` holds secrets, and `*.log` is noise. Excluding them keeps the context small and prevents secrets from entering the image.

**5.**
```dockerfile
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```
After editing `app.py`, only the last `COPY` layer is rebuilt.

**7.** Change `FROM` to `python:3.12-alpine`. The image is smaller, but pip may need to compile packages that have no musl wheels, which makes builds slow or fail. Slim is the safer default.

**8.**
```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
```
`docker build --build-arg APP_VERSION=2.0 -t devops-sample:2.0 .` then run it and `curl localhost:8080/` shows `"version":"2.0"`.

**9.** The exec form runs gunicorn as PID 1, so it receives SIGTERM and stops quickly. The shell form runs `sh -c gunicorn ...`, and `sh` may not forward the signal, so `docker stop` waits 10 seconds and then sends SIGKILL.

**10.** Running `docker build -t x /some/other/folder` makes that folder the context. `COPY app.py .` looks for `app.py` inside the context. If the file is not there, the build fails. The context cannot contain `../` paths.

**11.** `COPY .env .` stores the file in a layer. A later `RUN rm .env` creates a new layer that hides it, but the layer with the file still exists in the image, and `docker save` or `docker history` tools can read it. Never copy secrets. Rotate any secret that was copied.

**12.**
```dockerfile
FROM golang:1.22 AS build
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -o /app main.go

FROM gcr.io/distroless/static
COPY --from=build /app /app
ENTRYPOINT ["/app"]
```
The final image is a few MB, while `golang:1.22` is around 800 MB.

**13.**
```bash
docker exec good pkill -f gunicorn
docker inspect --format '{{.State.Health.Status}}' good    # unhealthy after a few failed checks
```
