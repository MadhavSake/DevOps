# Hints: Class 02

- **Task 3:** The output has a `Type` column that shows the source (environment variable, config file, shared credentials, SSO, login).
- **Task 4:** `git init`, `git add .`, `git commit -m "first commit"`, `git remote add origin <url>`, `git push -u origin main`. If push fails, check your GitHub authentication.
- **Task 5:** `--rm` removes the container on exit. `docker ps -a` should not list it.
- **Task 6:** `aws configure --profile second`, then `aws sts get-caller-identity --profile second`.
- **Task 7:** Cross-filesystem access between Windows and Linux is slower.
- **Task 8:** The error mentions the Docker daemon socket. Starting Docker Desktop and enabling WSL integration fixes it.
