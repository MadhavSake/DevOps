# Week 4 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## Containers and images ([Class 16](../06-docker/class-16-containers-and-images/interview-questions.md))

1. Image vs container? Container vs VM?
2. What do namespaces and cgroups do?
3. Why avoid the `latest` tag?
4. A container is killed with exit code 137. What happened?
5. A teammate edits a config file inside a running container. Is that fine?

## Dockerfile and multi-stage builds ([Class 17](../06-docker/class-17-dockerfile-multistage/interview-questions.md))

6. How does the Docker build cache work?
7. Why use a multi-stage build? Why a non-root user?
8. Your builds take 6 minutes for a small change. How do you speed them up?
9. `COPY .env .` then `RUN rm .env`. Is the secret safe?
10. `docker stop` takes 10 seconds. Why?

## Volumes and networks ([Class 18](../06-docker/class-18-volumes-and-networks/interview-questions.md))

11. Volume vs bind mount?
12. Why does `localhost` not reach another container?
13. Uploads vanish after every deploy. What do you change?
14. A database is published on `0.0.0.0:5432`. What is the risk?

## Compose and registries ([Class 19](../06-docker/class-19-compose-and-registries/interview-questions.md))

15. How do you make a service wait for another one?
16. How would you tag images in CI?
17. Your ECR bill is growing. What do you check?
18. When is Compose enough and when do you need Kubernetes?

## Trivy and Project #1 ([Class 20](../06-docker/class-20-week4-project-and-trivy/interview-questions.md))

19. A critical CVE is found the night before a release. What do you do?
20. Your scan is clean. Is the app secure?
21. How do you secure the image supply chain end to end?

## Self-score

| Score | Next step |
|-------|-----------|
| 17 to 21 answered clearly | Move on to Week 5 |
| 11 to 16 | Redo the practice tasks for the weak classes |
| Below 11 | Repeat the POCs, then retry |
