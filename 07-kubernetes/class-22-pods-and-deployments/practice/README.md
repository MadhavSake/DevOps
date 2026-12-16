# Practice: Class 22

## 🟢 Easy

1. Draw the chain Deployment, ReplicaSet, Pod. What does each level do?
2. Run `kubectl get deploy,rs,pods`. Explain the names of the ReplicaSet and the Pods.
3. What is the difference between `requests` and `limits`?
4. List the Pods of the Deployment with a label selector and show the node of each.

## 🟡 Medium

5. Change `maxUnavailable` to 0 and `maxSurge` to 1, then update the image. Explain the difference in how Pods are replaced.
6. Use `kubectl rollout history` with `--revision=2` to see what changed. Add `kubernetes.io/change-cause` as an annotation and see it in the history.
7. Scale to 0, then back to 3. What happens to the ReplicaSet and Pods in between?
8. Pause a rollout with `kubectl rollout pause`, change the image, resume it, and describe the behavior.
9. Run a Pod directly (`kubectl run test --image=busybox:1.36 -- sleep 3600`), delete it, and compare with deleting a Deployment's Pod.

## 🔴 Hard

10. Break-and-fix: change the selector of the Deployment to `app: other` and apply. Read the error and explain why Kubernetes rejects it.
11. Break-and-fix: set `limits.memory: 8Mi`. What happens to the Pods? Find `OOMKilled` and fix it.
12. Break-and-fix: set `requests.cpu: 100` (100 cores). Why are Pods `Pending` and how do you confirm it?
13. Scenario: a new release has a bug. Describe three ways to roll back (`rollout undo`, apply the old YAML from Git, Helm rollback later) and which one you prefer in a GitOps setup.

## Self-check

- I update through YAML files and `kubectl apply`.
- I read `rollout status`, `describe`, and `logs` when a rollout is stuck.
- I always set resource requests and limits.

Solutions: [solutions/README.md](solutions/README.md)
