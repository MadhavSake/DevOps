# Practice: Class 18

## 🟢 Easy

1. List volumes and networks. Which networks exist by default?
2. Create a volume, mount it in an alpine container, write a file, remove the container, and read the file from a second container.
3. Run a container with a read-only bind mount and try to write to it.
4. What is the difference between a named volume and a bind mount? When do you use each?

## 🟡 Medium

5. Run PostgreSQL with a named volume, create a table and a row, remove the container, start a new one with the same volume, and read the row. (`docker run -e POSTGRES_PASSWORD=devpass ... postgres:16`, then `docker exec -it ... psql -U postgres`)
6. Back up a volume into a `.tgz` file with a throwaway alpine container, delete the volume, and restore it.
7. Create two user-defined networks. Put container A on both, B on the first, and C on the second. Show which can reach which by name.
8. Use `docker network inspect` to find the subnet of a network and the IP of each container.
9. Publish a container port only on localhost with `-p 127.0.0.1:8080:80`. What is the difference from `-p 8080:80`?

## 🔴 Hard

10. Break-and-fix: a Postgres container exits right away with `database is uninitialized and superuser password is not specified`. Find it in the logs and fix it.
11. Break-and-fix: your web container cannot reach `db` and logs `could not translate host name "db"`. List three causes (network, name, timing) and how to check each.
12. Scenario: a team stores uploads in the container's filesystem. After a redeploy all uploads vanish. Propose two fixes and say which you prefer in AWS.
13. Show that `docker volume prune` deletes data. Create a volume with a file, stop using it, prune, and confirm the file is gone. Write the safety rule you will follow.

## Self-check

- I put data that matters in a volume or an external service.
- I reach other containers by name on a user-defined network.
- I never publish a database port without a reason.

Solutions: [solutions/README.md](solutions/README.md)
