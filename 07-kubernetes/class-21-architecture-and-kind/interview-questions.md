# Interview questions: Class 21 (Kubernetes architecture and kind)

## 🟢 Basic

<details>
<summary>1. What is Kubernetes and what problem does it solve?</summary>

A container orchestrator. It runs containers across many machines, keeps the desired number running, restarts failed ones, handles rolling updates, service discovery, and scaling.
</details>

<details>
<summary>2. Name the control-plane components.</summary>

API server, etcd, scheduler, and controller manager (plus the cloud controller manager on cloud providers).
</details>

<details>
<summary>3. What runs on a worker node?</summary>

The kubelet, the container runtime (containerd), and kube-proxy, plus the Pods.
</details>

<details>
<summary>4. What is a Pod?</summary>

The smallest deployable unit. It has one or more containers that share a network namespace (IP and localhost) and can share volumes.
</details>

## 🟡 Practical

<details>
<summary>5. What is the difference between declarative and imperative commands?</summary>

Imperative: you tell Kubernetes what to do (`kubectl run`, `kubectl delete pod`). Declarative: you describe the desired state in YAML and `kubectl apply` makes the cluster match it. Declarative files can live in Git and be reviewed.
</details>

<details>
<summary>6. What happens when you run `kubectl apply -f pod.yaml`?</summary>

The API server validates the object and stores it in etcd. The scheduler assigns a node. The kubelet on that node starts the containers through the runtime and reports status back.
</details>

<details>
<summary>7. What is a namespace and what does it not do?</summary>

A namespace groups and scopes object names and permissions. It does not isolate the network by default, and it is not a security boundary without NetworkPolicy and RBAC.
</details>

## 🔴 Scenario

<details>
<summary>8. A Pod is stuck in `Pending`. How do you find out why?</summary>

`kubectl describe pod` and read the Events. Typical reasons: not enough CPU or memory on any node, a node selector or taint that no node matches, an unbound PersistentVolumeClaim, or no nodes at all. Check `kubectl get nodes` and the resource requests.

**Interviewer looks for:** `describe` first, and the main causes.
</details>

<details>
<summary>9. You ran a delete command and found out it was the production cluster. How do you prevent this?</summary>

Always check `kubectl config current-context`, show the context in the shell prompt, use separate kubeconfig files or tools such as `kubectx`, use least-privilege roles (read-only by default), and require changes through Git and pipelines rather than manual commands.

**Interviewer looks for:** guardrails, not "be careful".
</details>

<details>
<summary>10. Why do teams use kind or minikube if they have EKS?</summary>

They are free and fast, so developers and CI can test manifests, Helm charts, and operators without cloud cost or waiting for infrastructure. The same YAML then runs on EKS.

**Interviewer looks for:** practical use of local clusters in CI.
</details>
