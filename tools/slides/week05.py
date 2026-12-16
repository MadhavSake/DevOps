"""Builds the five Week 5 (Kubernetes core) slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs_k8s  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)
LEFT = PP_ALIGN.LEFT
RECT = MSO_SHAPE.RECTANGLE


# ------------------------------------------------------------- diagrams
def diagram_architecture(d):
    s = d.canvas("Kubernetes architecture")
    d.box(s, 0.7, 1.6, 6.0, 4.6, "", PANEL, shape=RECT, line=BLUE)
    d.label(s, 0.8, 1.65, 5.8, 0.4, "Control plane", 20, BLUE, True, align=LEFT)
    for i, name in enumerate(["API server", "etcd", "Scheduler", "Controller manager"]):
        d.box(s, 1.0 + (i % 2) * 2.8, 2.3 + (i // 2) * 1.6, 2.5, 1.2, name, BLUE if i == 0 else NAVY, size=18)
    d.box(s, 7.1, 1.6, 5.5, 4.6, "", PANEL, shape=RECT, line=GREEN)
    d.label(s, 7.2, 1.65, 5.3, 0.4, "Worker nodes", 20, GREEN, True, align=LEFT)
    d.box(s, 7.4, 2.3, 2.4, 1.2, "kubelet", NAVY, size=18)
    d.box(s, 10.0, 2.3, 2.4, 1.2, "kube-proxy", NAVY, size=18)
    d.box(s, 7.4, 3.9, 5.0, 0.9, "container runtime (containerd)", MUTED, size=16)
    for i in range(3):
        d.box(s, 7.4 + i * 1.7, 5.0, 1.5, 0.9, "Pod", GREEN, size=16)
    d.arrow(s, 6.7, 2.9, 7.1, 2.9, MUTED, 3)
    d.label(s, 0.7, 6.4, 11.9, 0.5, "kubectl and CI tools talk only to the API server.", 18)


def diagram_chain(d):
    s = d.canvas("Deployment, ReplicaSet, Pod")
    d.box(s, 4.9, 1.6, 3.5, 1.0, "Deployment web\nreplicas: 3", NAVY, size=20)
    d.box(s, 4.9, 3.1, 3.5, 1.0, "ReplicaSet web-7d9c8\nkeeps 3 Pods", BLUE, size=18)
    d.arrow(s, 6.65, 2.6, 6.65, 3.1, MUTED, 3)
    for i in range(3):
        d.box(s, 3.6 + i * 2.5, 4.7, 2.2, 0.9, f"Pod {i + 1}", GREEN, size=20)
        d.arrow(s, 6.65, 4.1, 4.7 + i * 2.5, 4.7, MUTED, 3)
    d.label(s, 0.7, 5.9, 11.9, 0.9, "A new image creates a new ReplicaSet. The Deployment moves Pods across a few at a time.", 18)


def diagram_service(d):
    s = d.canvas("A Service in front of Pods")
    d.box(s, 0.9, 2.7, 2.4, 1.1, "Client\nPod", NAVY, size=20)
    d.box(s, 4.3, 2.3, 3.0, 1.9, "Service web\nClusterIP:80\nDNS: web", BLUE, size=20)
    d.arrow(s, 3.3, 3.25, 4.3, 3.25, MUTED, 4)
    for i, y in enumerate([1.6, 3.0, 4.4]):
        d.box(s, 8.9, y, 3.0, 1.0, f"Pod {i + 1}  :8080", GREEN, size=18)
        d.arrow(s, 7.3, 3.25, 8.9, y + 0.5, MUTED, 3)
    d.label(s, 0.7, 5.9, 11.9, 0.9, "selector: app=web picks the Pods. Only Ready Pods get traffic.\n"
            "Empty endpoints = selector or readiness is wrong.", 18, TEXT)


def diagram_config(d):
    s = d.canvas("ConfigMap and Secret into a Pod")
    d.box(s, 0.9, 1.9, 3.0, 1.1, "ConfigMap\nweb-config", BLUE, size=20)
    d.box(s, 0.9, 3.8, 3.0, 1.1, "Secret\nweb-secret", RED, size=20)
    d.box(s, 6.0, 1.7, 6.2, 3.4, "", PANEL, shape=RECT, line=GREEN)
    d.label(s, 6.1, 1.75, 6.0, 0.4, "Pod", 20, GREEN, True, align=LEFT)
    d.box(s, 6.4, 2.3, 5.4, 0.9, "env: APP_VERSION, LOG_LEVEL", NAVY, size=18)
    d.box(s, 6.4, 3.4, 5.4, 0.9, "env: DB_PASSWORD", NAVY, size=18)
    d.box(s, 6.4, 4.4, 5.4, 0.5, "file: /etc/app/app.properties", MUTED, size=14)
    d.arrow(s, 3.9, 2.45, 6.4, 2.75, MUTED, 3)
    d.arrow(s, 3.9, 4.35, 6.4, 3.85, MUTED, 3)
    d.arrow(s, 3.9, 2.8, 6.4, 4.65, MUTED, 2)
    d.label(s, 0.7, 5.5, 11.9, 1.2, "Env vars change only after a Pod restart. Mounted files update after a short delay.\n"
            "Base64 in a Secret is not encryption: use RBAC, encryption at rest, and an external store.", 18, TEXT)


def diagram_project(d):
    s = d.canvas("Project: the app on kind (namespace journey)")
    d.box(s, 0.7, 1.55, 11.9, 4.9, "", PANEL, shape=RECT, line=BLUE)
    d.label(s, 0.8, 1.6, 4.0, 0.4, "namespace: journey", 16, BLUE, True, align=LEFT)
    d.box(s, 1.0, 3.0, 2.0, 1.2, "Service\nweb :80", BLUE, size=18)
    for i in range(3):
        d.box(s, 3.6, 2.1 + i * 1.2, 2.2, 0.9, f"web Pod {i + 1}", GREEN, size=16)
        d.arrow(s, 3.0, 3.6, 3.6, 2.55 + i * 1.2, MUTED, 2)
    d.box(s, 6.7, 3.0, 2.0, 1.2, "Service\nredis :6379", BLUE, size=18)
    d.box(s, 9.4, 3.0, 2.2, 1.2, "redis Pod", GREEN, size=18)
    for i in range(3):
        d.arrow(s, 5.8, 2.55 + i * 1.2, 6.7, 3.6, MUTED, 2)
    d.arrow(s, 8.7, 3.6, 9.4, 3.6, MUTED, 3)
    d.box(s, 3.6, 5.6, 2.2, 0.6, "ConfigMap + Secret", ORANGE, size=14)
    d.arrow(s, 4.7, 5.6, 4.7, 4.9, ORANGE, 2)


# --------------------------------------------------------------------- 21
def class21():
    d = Deck("Class 21: Architecture and kind")
    d.title_slide("Kubernetes Architecture and kind", "Desired state, a control plane, and a free local cluster",
                  "Class 21  |  Week 5 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain what Kubernetes does and why",
        "Name the control-plane and node components",
        "Read basic YAML and use kubectl",
        "Create a local cluster with kind",
    ])
    d.bullets("The idea: desired state", [
        "You declare: run 3 copies of this image",
        "Controllers compare desired state with actual state, again and again",
        "A Pod dies? A controller creates another",
        "This loop is called reconciliation",
        "EKS and GKE run the control plane for you",
    ], size=24)
    diagram_architecture(d)
    d.table("Components", ["Component", "Job"], [
        ["API server", "The front door. All requests go through it"],
        ["etcd", "Stores cluster state"],
        ["Scheduler", "Picks a node for each new Pod"],
        ["Controller manager", "Runs the reconciliation loops"],
        ["kubelet", "Starts containers on a node and reports health"],
        ["kube-proxy", "Service networking rules on each node"],
    ], [0.3, 0.7], size=20)
    d.code("Everything is YAML", """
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
""", "apiVersion + kind: what it is.  metadata: name and labels.  spec: the desired state.", size=22)
    d.table("kubectl basics", ["Command", "Use"], [
        ["kubectl get nodes / pods -A", "List objects"],
        ["kubectl apply -f file.yaml", "Create or update (declarative)"],
        ["kubectl describe pod name", "Details and events. First stop for problems"],
        ["kubectl logs name", "Container logs"],
        ["kubectl explain pod.spec", "Built-in docs"],
        ["kubectl config get-contexts", "Which clusters you can reach"],
    ], [0.45, 0.55], size=20)
    d.code("kind: Kubernetes in Docker", """
kind create cluster --config kind-config.yaml
kubectl get nodes -o wide                      # 3 nodes, each one a Docker container
docker ps --format "table {{.Names}}\\t{{.Image}}"
kubectl get pods -n kube-system                # the control-plane pods
kind delete cluster --name devops
""", "Free, fast, and the same kubectl commands as EKS.", size=19)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Wrong kubectl context", "kubectl config current-context first"],
        ["Imperative commands for everything", "Keep YAML in Git, use apply"],
        ["Forgot -n", "The object lands in default"],
        ["Not reading events", "kubectl describe shows why a Pod fails"],
        ["Docker Desktop has too little memory", "Give it at least 4 GB"],
    ], [0.45, 0.55], size=20)
    d.code("POC: first Pod", """
kubectl apply -f hello-pod.yaml
kubectl get pods -o wide
kubectl describe pod hello | tail -n 15      # Scheduled, Pulling, Pulled, Started
kubectl port-forward pod/hello 8082:80 &
curl -s localhost:8082 | head -n 4
kubectl delete -f hello-pod.yaml
""", size=19)
    interview(d, [
        ["What does Kubernetes do?", "Runs containers across machines, keeps the desired state, heals, scales, and rolls out updates"],
        ["What happens on kubectl apply?", "API server validates and stores in etcd, scheduler picks a node, kubelet starts the containers"],
        ["Pod stuck in Pending?", "kubectl describe pod: not enough CPU or memory, taints or selectors, unbound PVC"],
    ])
    d.bullets("Recap", [
        "Declare desired state, controllers make it real",
        "Control plane: API server, etcd, scheduler, controllers",
        "YAML + kubectl apply is the standard workflow",
        "Next class: Pods and Deployments",
    ])
    return d.save(out("07-kubernetes/class-21-architecture-and-kind/slides/class-21-architecture-and-kind.pptx"))


# --------------------------------------------------------------------- 22
def class22():
    d = Deck("Class 22: Pods and Deployments")
    d.title_slide("Pods, ReplicaSets, and Deployments", "Run, scale, update, and roll back",
                  "Class 22  |  Week 5 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain Deployment, ReplicaSet, and Pod",
        "Write a Deployment with resources and an update strategy",
        "Watch self-healing, scaling, and rolling updates",
        "Roll back a bad release",
    ])
    diagram_chain(d)
    d.code("A Deployment", """
apiVersion: apps/v1
kind: Deployment
metadata: { name: web }
spec:
  replicas: 3
  selector:
    matchLabels: { app: web }
  strategy:
    rollingUpdate: { maxUnavailable: 1, maxSurge: 1 }
  template:
    metadata:
      labels: { app: web }
    spec:
      containers:
        - name: web
          image: devops-sample:1.0
          resources:
            requests: { cpu: 50m, memory: 64Mi }
            limits:   { cpu: 200m, memory: 128Mi }
""", size=16)
    d.table("Important fields", ["Field", "Meaning"], [
        ["replicas", "How many Pods"],
        ["selector.matchLabels", "Which Pods the Deployment owns. Must match the template labels"],
        ["maxUnavailable / maxSurge", "How many Pods may be down or extra during an update"],
        ["requests", "What the scheduler reserves"],
        ["limits", "The cap. Over memory: OOMKilled. Over CPU: throttled"],
    ], [0.35, 0.65], size=20)
    d.picture("Self-healing (animated)",
              gif_path("07-kubernetes/class-22-pods-and-deployments", "heal.gif"),
              "Press F5 (slideshow) to play. The ReplicaSet keeps the count at 3.")
    d.picture("A rolling update (animated)",
              gif_path("07-kubernetes/class-22-pods-and-deployments", "rollout.gif"),
              "Press F5 (slideshow) to play. New Pods must be ready before old ones stop.")
    d.table("Rollout commands", ["Command", "Use"], [
        ["kubectl apply -f deployment.yaml", "Create or update (the file is the truth)"],
        ["kubectl rollout status deploy/web", "Watch an update"],
        ["kubectl rollout history deploy/web", "Revisions"],
        ["kubectl rollout undo deploy/web", "Roll back"],
        ["kubectl scale deploy web --replicas=5", "Scale (also change the file)"],
        ["kind load docker-image devops-sample:1.0 --name devops", "Make a local image visible to kind"],
    ], [0.55, 0.45], size=17)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Selector and template labels differ", "They must match"],
        ["image: latest", "Pin tags so rollbacks mean something"],
        ["No requests or limits", "Bad scheduling, noisy neighbors"],
        ["Image not loaded into kind", "kind load docker-image"],
        ["kubectl edit on live objects", "Change YAML in Git, apply"],
    ], [0.45, 0.55], size=20)
    d.code("POC: heal, scale, update, roll back", """
kubectl apply -f deployment.yaml ; kubectl get deploy,rs,pods -o wide
kubectl delete pod $(kubectl get pods -l app=web -o name | head -n 1)   # replaced
kubectl set image deploy/web web=devops-sample:does-not-exist
kubectl rollout status deploy/web --timeout=30s     # stuck, old Pods still serve
kubectl rollout undo deploy/web ; kubectl rollout status deploy/web
""", size=17)
    interview(d, [
        ["Deployment vs ReplicaSet vs Pod?", "Pod runs containers. ReplicaSet keeps N Pods. Deployment manages ReplicaSets and updates"],
        ["Requests vs limits?", "Requests are for scheduling. Limits are caps: OOMKilled over memory, throttled over CPU"],
        ["Pods show ImagePullBackOff after a deploy?", "describe pod for the reason. Old Pods keep serving. Fix the tag or credentials, or rollout undo"],
    ])
    d.bullets("Recap", [
        "Deployment, ReplicaSet, Pod",
        "Rolling updates avoid downtime. rollout undo rolls back",
        "Always set requests and limits",
        "Next class: Services and DNS",
    ])
    return d.save(out("07-kubernetes/class-22-pods-and-deployments/slides/class-22-pods-and-deployments.pptx"))


# --------------------------------------------------------------------- 23
def class23():
    d = Deck("Class 23: Services and DNS")
    d.title_slide("Services and Cluster DNS", "A stable address for changing Pods",
                  "Class 23  |  Week 5 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain why Pods need a Service",
        "Write a Service and choose a type",
        "Use cluster DNS names",
        "Debug a Service with empty endpoints",
    ])
    diagram_service(d)
    d.code("A Service", """
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  type: ClusterIP
  selector:
    app: web
  ports:
    - name: http
      port: 80            # what clients call
      targetPort: 8080    # the container port
""", size=22)
    d.table("Service types", ["Type", "Reach it from", "Use"], [
        ["ClusterIP", "Inside the cluster", "Internal services (default)"],
        ["NodePort", "nodeIP:30000-32767", "Simple tests"],
        ["LoadBalancer", "A cloud load balancer", "Internet traffic (ALB or NLB on AWS)"],
        ["ExternalName", "A DNS alias", "Point to an outside service"],
    ], [0.22, 0.34, 0.44], size=20)
    d.bullets("Cluster DNS", [
        "Name: <service>.<namespace>.svc.cluster.local",
        "Same namespace: just web",
        "Other namespace: web.dev",
        "The app calls redis:6379 or http://web/, never an IP",
        "Same idea as Compose service names",
    ], size=24)
    d.table("Debugging a Service", ["Step", "Command"], [
        ["1. Pods Running and Ready?", "kubectl get pods -l app=web"],
        ["2. Endpoints empty?", "kubectl get endpoints web"],
        ["3. targetPort right?", "kubectl describe svc web"],
        ["4. Test from inside", "kubectl run tmp --rm -it --image=curlimages/curl -- curl http://web"],
        ["5. DNS", "nslookup web (inside a Pod)"],
    ], [0.38, 0.62], size=19)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Selector does not match labels", "kubectl get pods --show-labels"],
        ["Wrong targetPort", "Use the container's port"],
        ["Pods not Ready", "A Service sends traffic only to Ready Pods"],
        ["Pod IPs in config", "Use the Service DNS name"],
        ["NodePort in production", "Ingress or LoadBalancer"],
    ], [0.45, 0.55], size=20)
    d.code("POC: reach it, break it, fix it", """
kubectl apply -f deployment.yaml -f service.yaml
kubectl get endpoints web                       # 3 Pod IPs
kubectl run tmp --rm -it --restart=Never --image=curlimages/curl -- curl -s http://web/

kubectl patch svc web -p '{"spec":{"selector":{"app":"webb"}}}'
kubectl get endpoints web                       # <none>
kubectl apply -f service.yaml                   # fixed
""", size=17)
    interview(d, [
        ["Why do we need a Service?", "Pod IPs change. A Service gives a stable IP and DNS name and load balances across Ready Pods"],
        ["Endpoints show <none>. Why?", "No Ready Pod matches the selector: wrong labels, wrong namespace, or Pods not Ready"],
        ["Endpoints exist but connection refused?", "Wrong targetPort, app bound to 127.0.0.1, or a NetworkPolicy"],
    ])
    d.bullets("Recap", [
        "A Service is a stable name and IP in front of changing Pods",
        "ClusterIP internal, LoadBalancer external",
        "Empty endpoints mean selector or readiness is wrong",
        "Next class: ConfigMaps and Secrets",
    ])
    return d.save(out("07-kubernetes/class-23-services-and-dns/slides/class-23-services-and-dns.pptx"))


# --------------------------------------------------------------------- 24
def class24():
    d = Deck("Class 24: ConfigMaps and Secrets")
    d.title_slide("ConfigMaps and Secrets", "One image, many environments",
                  "Class 24  |  Week 5 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Keep configuration out of the image",
        "Inject ConfigMaps and Secrets as env vars and files",
        "Know why base64 is not encryption",
        "Know how config changes reach a running Pod",
    ])
    diagram_config(d)
    d.code("ConfigMap and Secret", """
apiVersion: v1
kind: ConfigMap
metadata: { name: web-config }
data:
  APP_VERSION: "1.0"
  LOG_LEVEL: "info"
---
apiVersion: v1
kind: Secret
metadata: { name: web-secret }
type: Opaque
stringData:
  DB_PASSWORD: "demo-only"
""", size=19)
    d.code("Use them in a Pod", """
envFrom:
  - configMapRef: { name: web-config }
env:
  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef: { name: web-secret, key: DB_PASSWORD }
volumeMounts:
  - { name: config, mountPath: /etc/app, readOnly: true }
""", size=19)
    d.table("Making Secrets safer", ["Practice", "Why"], [
        ["No real values in Git", "History is forever"],
        ["RBAC on Secrets", "Read access equals the value"],
        ["Encryption at rest (EKS: KMS)", "etcd holds encrypted data"],
        ["AWS Secrets Manager + External Secrets", "Central rotation and audit (Week 12)"],
        ["IAM roles for Pods (IRSA, Pod Identity)", "No stored AWS keys"],
    ], [0.45, 0.55], size=19)
    d.table("How changes reach the Pod", ["Method", "After a change"], [
        ["Environment variables", "No change until the Pod restarts"],
        ["Mounted files", "Updated after a short delay (not with subPath)"],
        ["Restart", "kubectl rollout restart deploy/web"],
        ["Automatic rollout", "A config hash annotation (Helm: checksum/config)"],
    ], [0.35, 0.65], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["base64 is secure", "It is only encoding"],
        ["Committing Secret manifests", "Sealed Secrets or an external store"],
        ["Expecting env vars to update live", "Restart the Pods"],
        ["Wrong key name", "CreateContainerConfigError: read describe"],
        ["Wrong namespace", "The object must be in the Pod's namespace"],
    ], [0.45, 0.55], size=20)
    d.code("POC: prove base64 is not protection", """
kubectl apply -f config-deploy.yaml
kubectl exec $POD -- env | grep -E "APP_VERSION|DB_PASSWORD"
kubectl get secret web-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d

# change APP_VERSION in the ConfigMap, apply: env var still old
kubectl rollout restart deploy/web                # now it is new
""", size=18)
    interview(d, [
        ["Is a Secret encrypted?", "Not by default, only base64. Use RBAC, KMS encryption at rest, and an external secret store"],
        ["ConfigMap changed but the app shows the old value?", "Env vars need a restart. subPath mounts never update. The app may read the file only at start"],
        ["How do you manage prod secrets on EKS?", "Secrets Manager with External Secrets or CSI, IAM roles for Pods, KMS, RBAC, rotation"],
    ])
    d.bullets("Recap", [
        "ConfigMap for settings, Secret for sensitive values",
        "Inject as env vars or files. Neither goes into the image",
        "Base64 is not encryption",
        "Next class: the Week 5 project",
    ])
    return d.save(out("07-kubernetes/class-24-configmaps-and-secrets/slides/class-24-configmaps-and-secrets.pptx"))


# --------------------------------------------------------------------- 25
def class25():
    d = Deck("Class 25: Week 5 mini project")
    d.title_slide("Week 5 Mini Project", "The app and Redis on kind",
                  "Class 25  |  Week 5 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Revise Week 5",
        "Run a complete app on Kubernetes with your own manifests",
        "Test failures on purpose",
        "Deliver it through pull requests",
    ])
    d.table("Week 5 revision", ["Class", "You should be able to"], [
        ["21", "Name the components, create a kind cluster, use kubectl and contexts"],
        ["22", "Write a Deployment, scale, roll out, and roll back"],
        ["23", "Write a Service, use DNS, debug empty endpoints"],
        ["24", "Inject ConfigMaps and Secrets, explain base64"],
    ], [0.12, 0.88], size=20)
    diagram_project(d)
    d.table("Project requirements", ["#", "Object"], [
        ["1", "Namespace journey"],
        ["2", "Redis Deployment and Service redis"],
        ["3", "ConfigMap web-config and Secret web-secret"],
        ["4", "Web Deployment (3 replicas, probes next week), requests and limits"],
        ["5", "Web Service (port 80 to 8080)"],
        ["6", "Labels app and part-of on everything"],
    ], [0.1, 0.9], size=20)
    d.code("Deploy and test", """
docker build -t devops-sample:1.0 06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
kubectl apply -f k8s/
kubectl get all -n journey
kubectl port-forward svc/web 8080:80 -n journey &
for i in 1 2 3; do curl -s localhost:8080/; echo; done        # hits 1, 2, 3
""", size=19)
    d.table("Failure tests", ["Test", "Expected"], [
        ["Delete a web Pod", "A new Pod appears. The Service keeps working"],
        ["Delete the Redis Pod", "Recovers. Hits restart (no volume)"],
        ["Bad image tag", "ErrImagePull. Old Pods keep serving. rollout undo"],
        ["Wrong Service selector", "Endpoints empty"],
        ["Wrong secret key name", "CreateContainerConfigError"],
    ], [0.35, 0.65], size=20)
    d.bullets("What good looks like", [
        "kubectl apply -f k8s/ builds everything. kubectl delete -f k8s/ removes it",
        "Consistent names, labels, and ports",
        "Every container has requests and limits",
        "No real secrets in Git",
        "README with a diagram and your failure table",
    ], size=24)
    interview(d, [
        ["Release is broken in production?", "Check what changed, roll back first to restore service, then find the root cause"],
        ["Redis restarted and data was lost?", "No volume. Use a PVC or StatefulSet, or a managed service like ElastiCache"],
        ["What do you test before production?", "Failures, rollouts and rollbacks, resources, probes, config, logs, security, backups"],
    ])
    d.bullets("Recap and next week", [
        "You can describe, deploy, expose, configure, and debug an app on Kubernetes",
        "Week 6: Ingress, probes, resources, HPA, Helm, RBAC, NetworkPolicy, troubleshooting",
        "Update your portfolio repo and the Week 5 interview sheet",
    ])
    return d.save(out("07-kubernetes/class-25-week5-mini-project/slides/class-25-week5-mini-project.pptx"))


if __name__ == "__main__":
    gifs_k8s.heal_gif(gif_path("07-kubernetes/class-22-pods-and-deployments", "heal.gif"))
    gifs_k8s.rollout_gif(gif_path("07-kubernetes/class-22-pods-and-deployments", "rollout.gif"))
    warnings = []
    for fn in (class21, class22, class23, class24, class25):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)
