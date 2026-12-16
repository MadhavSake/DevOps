# Class 21: Kubernetes Architecture and a Local kind Cluster

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Weeks 1 to 4, especially Docker (classes 16 to 19)

Kubernetes (K8s) runs containers across many machines and keeps them healthy. It restarts failed containers, scales them, rolls out new versions, and gives them stable networking. EKS (Week 10) is Kubernetes managed by AWS. Today you learn the parts and create your own cluster with **kind**.

## 1. What problem does Kubernetes solve?

Docker runs a container on one machine. In production you need:

- Many copies of an app, across many machines
- Automatic restart when something crashes
- Rolling updates without downtime
- Service discovery and load balancing
- Config and secrets handling

You tell Kubernetes the **desired state** ("run 3 copies of this image"). Kubernetes keeps making the **actual state** match it. This loop is called **reconciliation**.

## 2. Architecture

```
                 Control plane                               Worker nodes
  +--------------------------------------------+   +-------------------------------+
  | API server  <- kubectl, CI, other tools    |   | kubelet  (starts the pods)    |
  | etcd        (the cluster database)         |   | container runtime (containerd)|
  | scheduler   (picks a node for each pod)    |   | kube-proxy (service networking)|
  | controller manager (reconciliation loops)  |   | [pod] [pod] [pod]             |
  +--------------------------------------------+   +-------------------------------+
```

| Component | Job |
|-----------|-----|
| **API server** | The front door. Every command and every component talks to it |
| **etcd** | Stores the cluster state |
| **Scheduler** | Chooses a node for a new pod (resources, rules) |
| **Controller manager** | Runs the loops that create pods, replace failed ones, and so on |
| **kubelet** | The agent on each node. Starts containers and reports health |
| **kube-proxy** | Programs the node's network rules for Services |
| **Container runtime** | Runs containers (containerd) |

In EKS and GKE the provider runs the control plane for you. You manage workers (or use serverless nodes).

## 3. Main objects

| Object | What it is |
|--------|-----------|
| **Pod** | The smallest unit: one or more containers sharing a network and storage |
| **Deployment** | Keeps N pods running and manages updates (Class 22) |
| **Service** | A stable address and load balancing for pods (Class 23) |
| **ConfigMap / Secret** | Configuration and sensitive data (Class 24) |
| **Namespace** | A virtual folder to group and isolate objects |
| **Node** | A machine in the cluster |

Everything is defined in **YAML** and sent to the API server:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hello
  labels:
    app: hello
spec:
  containers:
    - name: web
      image: nginx:1.27
```

`apiVersion` and `kind` say what it is. `metadata` names it and adds labels. `spec` is the desired state. Kubernetes adds `status` (the actual state).

## 4. kubectl

| Command | Use |
|---------|-----|
| `kubectl get nodes` | List nodes |
| `kubectl get pods -A` | Pods in all namespaces |
| `kubectl apply -f file.yaml` | Create or update from a file (declarative) |
| `kubectl describe pod name` | Details and events (first place to look when something is wrong) |
| `kubectl logs name` | Container logs |
| `kubectl delete -f file.yaml` | Delete what the file defines |
| `kubectl explain pod.spec` | Built-in docs for any field |
| `kubectl api-resources` | All object types |
| `kubectl config get-contexts` | Which clusters kubectl knows |

Add `-n namespace` to target a namespace and `-o yaml` or `-o wide` for more output.

**kubeconfig** (`~/.kube/config`) stores clusters, users, and contexts. A context says "this cluster, this user, this namespace". Always check `kubectl config current-context` before running commands, so you do not change the wrong cluster.

## 5. Namespaces

Default namespaces: `default`, `kube-system` (system components), `kube-public`, `kube-node-lease`. Use your own namespaces to separate apps and environments.

```bash
kubectl create namespace dev
kubectl get pods -n dev
```

## 6. kind: Kubernetes in Docker

kind runs each Kubernetes node as a Docker container. It is free, starts in a minute, and is great for learning and CI.

```bash
kind create cluster --config kind-config.yaml
kubectl get nodes
kind delete cluster --name devops
```

Other local options are minikube and k3d. The kubectl commands are the same everywhere.

## Real projects

- Teams run the same manifests in kind (CI tests), a dev cluster, and production (EKS)
- `kubectl describe` and `kubectl logs` are the first tools in any incident
- Contexts and namespaces prevent "I ran it on prod" mistakes

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Running kubectl against the wrong context | `kubectl config current-context` first |
| Using `kubectl run` and `edit` for everything | Keep YAML in Git and use `apply` |
| Forgetting `-n` | The object is created in `default` |
| Not reading events | `kubectl describe` shows why a pod is pending or failing |
| Treating a Pod like a VM | Pods are disposable. Use a Deployment |
| Not enough Docker memory for kind | Give Docker Desktop at least 4 GB |

## Recap

- You declare desired state. Controllers make reality match it.
- Control plane: API server, etcd, scheduler, controllers. Nodes: kubelet, kube-proxy, runtime.
- YAML plus `kubectl apply` is the standard workflow.
- kind gives you a free local cluster.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)
