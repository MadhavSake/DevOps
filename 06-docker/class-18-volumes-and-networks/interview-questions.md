# Interview questions: Class 18 (Volumes and networks)

## 🟢 Basic

<details>
<summary>1. Why do containers lose data and how do you keep it?</summary>

Data written to a container's writable layer is deleted when the container is removed. Keep data in a volume, a bind mount, or an external service such as a database or S3.
</details>

<details>
<summary>2. What is the difference between a volume and a bind mount?</summary>

A volume is managed by Docker and stored in Docker's area, which makes it portable and the best choice for persistent data. A bind mount maps a specific host path into the container, which is convenient in development.
</details>

<details>
<summary>3. What are the main Docker network drivers?</summary>

`bridge` (default, containers on one host), `host` (shares the host network), `none`, and `overlay` for multi-host setups.
</details>

<details>
<summary>4. How do containers find each other by name?</summary>

On a user-defined bridge network (and in Docker Compose), Docker runs an internal DNS that resolves container and service names. The default bridge does not provide name resolution.
</details>

## 🟡 Practical

<details>
<summary>5. Why does `localhost` not work to reach another container?</summary>

Inside a container, `localhost` is the container itself, not the host or another container. Use the other container's name on a shared network.
</details>

<details>
<summary>6. How do you back up a volume?</summary>

Run a temporary container that mounts the volume and a host folder, then `tar` the data into the host folder. For databases, prefer the database's own tools (`pg_dump`) for consistent backups.
</details>

<details>
<summary>7. What is the difference between `EXPOSE` and `-p`?</summary>

`EXPOSE` documents the port inside the image. `-p host:container` actually publishes it on the host. Containers on the same network can reach each other's ports without publishing.
</details>

## 🔴 Scenario

<details>
<summary>8. An app stores uploaded files on the container filesystem. After each deploy the files are gone. What do you do?</summary>

Make the container stateless: store uploads in object storage (S3), and keep only metadata in a database. A volume would work for one host but not across several hosts or after rescheduling. In Kubernetes use external storage or a PersistentVolume with the right access mode.

**Interviewer looks for:** stateless design and the right AWS service.
</details>

<details>
<summary>9. Your app cannot connect to the database container. How do you troubleshoot?</summary>

Check both are running (`docker ps`), on the same user-defined network, and that the host name matches the service name. Check the DB logs and port, and test from inside the app container (`docker exec ... nc -zv db 5432`). Check that the DB was ready before the app started.

**Interviewer looks for:** a layered approach (network, name, port, readiness).
</details>

<details>
<summary>10. A database container is published on `0.0.0.0:5432` on a cloud server. What is the risk?</summary>

Anyone who can reach the host can try to connect, and Docker's published ports can bypass host firewall rules. Do not publish database ports. Put the database on an internal network and let only the app container reach it, and use security groups to limit access.

**Interviewer looks for:** attack-surface awareness.
</details>
