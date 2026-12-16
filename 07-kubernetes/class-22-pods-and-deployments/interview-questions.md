# Interview questions: Class 22 (Pods, ReplicaSets, Deployments)

## 🟢 Basic

<details>
<summary>1. What is the difference between a Pod, a ReplicaSet, and a Deployment?</summary>

A Pod is the smallest unit and runs containers. A ReplicaSet keeps a set number of identical Pods running. A Deployment manages ReplicaSets and gives rolling updates and rollbacks.
</details>

<details>
<summary>2. What do labels and selectors do?</summary>

Labels are key-value tags on objects. Selectors choose objects by label. Deployments find their Pods this way, and Services find the Pods they send traffic to.
</details>

<details>
<summary>3. What is the difference between resource requests and limits?</summary>

Requests are the amount the scheduler reserves for placement. Limits are the maximum allowed. Exceeding the memory limit kills the container (OOMKilled). Exceeding the CPU limit throttles it.
</details>

<details>
<summary>4. How do you scale a Deployment?</summary>

Change `replicas` in the manifest and apply it (best), or `kubectl scale deploy name --replicas=N`. Autoscaling with HPA comes in Week 6.
</details>

## 🟡 Practical

<details>
<summary>5. How does a rolling update work?</summary>

The Deployment creates a new ReplicaSet and gradually scales it up while scaling the old one down, within `maxSurge` and `maxUnavailable`. Pods are replaced only as new ones become ready, so the service stays available.
</details>

<details>
<summary>6. How do you roll back a bad release?</summary>

`kubectl rollout undo deploy/name` to go to the previous revision, or apply the previous manifest from Git. With Helm, `helm rollback`. In GitOps, revert the commit.
</details>

<details>
<summary>7. Why do you pin image tags instead of using `latest`?</summary>

`latest` changes, so Pods on different nodes can run different code, and a rollback has no meaning. A pinned tag (or digest) makes a rollout repeatable and auditable.
</details>

## 🔴 Scenario

<details>
<summary>8. After a deployment, new Pods are in `ImagePullBackOff`. What do you do?</summary>

Run `kubectl describe pod` to read the error (wrong tag, missing image, no registry access or credentials). The old Pods keep serving, so there is time to fix. Correct the tag or add the registry credentials (imagePullSecrets or IAM role for ECR), apply again, or roll back with `kubectl rollout undo`.

**Interviewer looks for:** reading events, and knowing that rolling updates protect availability.
</details>

<details>
<summary>9. A Pod restarts again and again with status `OOMKilled`. What now?</summary>

The container passed its memory limit. Check `kubectl describe pod` and usage with `kubectl top`. Find out whether it is a leak or a limit that is too low. Raise the limit with a reason, fix the leak, and monitor. Keep requests close to real usage.

**Interviewer looks for:** diagnosis before raising limits.
</details>

<details>
<summary>10. Someone scaled a Deployment by hand with `kubectl scale`, and the next pipeline run set it back. Why?</summary>

The pipeline applies the manifest, which still says the old `replicas` value, so the manual change was overwritten. The Git manifest is the source of truth. Change it there, or use an HPA and remove `replicas` from the manifest so autoscaling owns it.

**Interviewer looks for:** understanding of declarative state.
</details>
