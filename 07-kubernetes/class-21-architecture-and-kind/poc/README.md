# POC 21: Install kubectl and kind, create a cluster, and explore it

**Goal:** A working three-node Kubernetes cluster on your laptop, and a first look at its parts.
**Time:** 30 min
**Track:** Local (Docker Desktop, WSL Ubuntu). Cost: free. Give Docker Desktop at least 4 GB of memory.

File: [kind-config.yaml](kind-config.yaml). It defines one control-plane node and two workers, and maps ports for Ingress in Week 6.

## Part A: install the tools (Ubuntu)

Check the current install steps first, because versions change: [kubectl](https://kubernetes.io/docs/tasks/tools/) and [kind](https://kind.sigs.k8s.io/docs/user/quick-start/#installation).

```bash
# kubectl (latest stable)
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
kubectl version --client

# kind (check the quick-start page for the current version number)
KIND_VERSION=v0.24.0
curl -Lo ./kind "https://kind.sigs.k8s.io/dl/${KIND_VERSION}/kind-linux-amd64"
sudo install -o root -g root -m 0755 kind /usr/local/bin/kind
kind version
```

If a command fails, use the exact commands on the official pages. Do not pipe unknown scripts into `sudo`.

## Part B: create the cluster

```bash
docker ps                     # Docker must work
kind create cluster --config kind-config.yaml
```

Expected: a few lines ending with "Set kubectl context to kind-devops".

```bash
kubectl cluster-info --context kind-devops
kubectl config current-context
kubectl get nodes -o wide
docker ps --format "table {{.Names}}\t{{.Image}}"
```

Expected: three nodes in `Ready` state, and three Docker containers named `devops-control-plane`, `devops-worker`, and `devops-worker2`. Each node **is** a container.

## Part C: explore

```bash
kubectl get namespaces
kubectl get pods -A
kubectl get pods -n kube-system -o wide
```

Find these in `kube-system`: `kube-apiserver`, `etcd`, `kube-scheduler`, `kube-controller-manager` (control plane), and `kube-proxy` and `kindnet` (on every node).

```bash
kubectl describe node devops-worker | head -n 40
kubectl api-resources | head -n 20
kubectl explain pod.spec.containers.image
```

## Part D: your first Pod

```bash
cat <<'EOF' > hello-pod.yaml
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
      ports:
        - containerPort: 80
EOF
kubectl apply -f hello-pod.yaml
kubectl get pods -o wide
kubectl describe pod hello | tail -n 15
kubectl port-forward pod/hello 8082:80 &
sleep 2 && curl -s localhost:8082 | head -n 4
kill %1
kubectl delete -f hello-pod.yaml
```

Read the **Events** at the end of `describe`: Scheduled, Pulling, Pulled, Created, Started. That is the path of a Pod.

## Part E: namespaces and contexts

```bash
kubectl create namespace dev
kubectl apply -f hello-pod.yaml -n dev
kubectl get pods -n dev
kubectl get pods                       # nothing in default
kubectl delete namespace dev           # deletes everything inside it
kubectl config get-contexts
```

## Verify

- Three nodes are `Ready`.
- You found the control-plane pods in `kube-system`.
- You read the scheduling events of a Pod.
- You know which context kubectl is using.

## Cleanup

Keep the cluster for the next classes. To remove it:

```bash
kind delete cluster --name devops
```

If Docker is short of memory, stop it when you are not studying: `docker stop $(docker ps -q --filter name=devops)` and start again with `docker start ...`.
