# Practice: Class 17

## 🟢 Easy

1. Write a Dockerfile for a one-file shell script that prints "hello" using `alpine`. Build and run it.
2. What is the difference between `COPY` and `ADD`? Which one should you prefer?
3. What does `EXPOSE 8080` do? Does it publish the port?
4. Add a `.dockerignore` that excludes `.git`, `.env`, and `*.log`. Explain why each matters.

## 🟡 Medium

5. Change the order of the instructions in `Dockerfile.bad` so dependencies are installed before the code is copied. Measure the rebuild time after editing `app.py`.
6. Use `docker history` to find the largest layer in `devops-sample:1.0`. What is in it?
7. Switch the base image from `python:3.12-slim` to `python:3.12-alpine`. Does the build still work? Compare the sizes and write down one risk of alpine for Python.
8. Pass a build argument (`ARG APP_VERSION`) and bake it into the image as `ENV APP_VERSION`. Build with `--build-arg APP_VERSION=2.0` and check it in the response of `/`.
9. Explain the difference between `CMD ["gunicorn", ...]` and `CMD gunicorn ...`. Show what happens to `docker stop` time for each (hint: signals).

## 🔴 Hard

10. Break-and-fix: the build fails with `COPY failed: file not found`. Reproduce it by running `docker build` from the wrong folder, and explain the build context.
11. Break-and-fix: add a line `COPY .env .` to the Dockerfile. Show that the secret is now readable in the image (`docker run --rm devops-sample:test cat .env`) and explain why deleting it in a later `RUN rm` layer does not remove it from the image.
12. Write a multi-stage Dockerfile for a tiny Go program (`package main; func main(){println("hi")}`) that builds in `golang:1.22` and runs in `scratch` or `gcr.io/distroless/static`. Compare the final size with the builder image.
13. Add a `HEALTHCHECK`, stop the app inside the container on purpose, and watch the status change from `healthy` to `unhealthy`.

## Self-check

- I order Dockerfile steps to use the cache.
- I always set a non-root user.
- I never copy secrets into an image.

Solutions: [solutions/README.md](solutions/README.md)
