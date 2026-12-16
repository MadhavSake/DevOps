# Practice: Class 16

## 🟢 Easy

1. Run `docker run --rm alpine echo hi`. What does `--rm` do?
2. Start `nginx` on host port 9090. Prove it answers with `curl`.
3. List running and stopped containers. What is the difference between `docker ps` and `docker ps -a`?
4. Remove all stopped containers with one command (`docker container prune`). Explain what it will and will not delete.

## 🟡 Medium

5. Run two nginx containers on ports 8081 and 8082 from the same image. Show that they have different container IDs but the same image ID.
6. Start a container, create a file inside it with `docker exec`, then `docker restart` it. Is the file still there? Now `docker rm` it and start a new one. Explain both results.
7. Pass an environment variable to a container and read it from inside with `docker exec ... env`.
8. Use `docker inspect` with `--format` to print only the IP address of a container.
9. Compare `docker run -p 8080:80` with `docker run -P`. What does the second one do?

## 🔴 Hard

10. Break-and-fix: `docker run -d --name web nginx` runs, but `curl localhost:8080` fails. Find the cause and fix it (two ways: restart with `-p`, or find the container IP).
11. Break-and-fix: a container exits immediately. Use `docker ps -a`, `docker logs`, and the exit code to find out why, using this example: `docker run --name broken alpine sh -c "exit 3"`.
12. Run a container with `--memory 32m` and a program that allocates more. Show the exit code and explain 137 (128 plus signal 9).
13. Explain with a diagram why 100 containers of the same image do not use 100 times the disk space (layers and copy-on-write).

## Self-check

- I can explain image vs container and container vs VM.
- I never rely on data inside a container.
- I can find out why a container exited.

Solutions: [solutions/README.md](solutions/README.md)
