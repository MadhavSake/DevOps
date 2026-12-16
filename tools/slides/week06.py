"""Builds the five Week 6 (Kubernetes production) slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs_k8s2  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)
LEFT = PP_ALIGN.LEFT
RECT = MSO_SHAPE.RECTANGLE


# ------------------------------------------------------------- diagrams
def diagram_ingress(d):
    s = d.canvas("Ingress: one entry point, many Services")
    d.box(s, 0.7, 2.7, 1.9, 1.0, "Internet", NAVY, size=20)
    d.box(s, 3.1, 2.5, 2.4, 1.4, "Load balancer\n(ALB / NGINX)", BLUE, size=18)
    d.box(s, 6.0, 2.5, 2.4, 1.4, "Ingress\ncontroller", BLUE, size=18)
    d.arrow(s, 2.6, 3.2, 3.1, 3.2, MUTED, 4)
    d.arrow(s, 5.5, 3.2, 6.0, 3.2, MUTED, 4)
    for i, (host, svc) in enumerate([("web.example.com", "Service web"), ("api.example.com", "Service api"),
                                     ("example.com/shop", "Service shop")]):
        y = 1.5 + i * 1.4
        d.arrow(s, 8.4, 3.2, 9.0, y + 0.45, MUTED, 3)
        d.box(s, 9.0, y, 3.5, 0.9, svc, GREEN, size=18)
        d.label(s, 8.7, y + 0.9, 4.0, 0.4, host, 14)
    d.label(s, 0.7, 5.9, 8.0, 0.9, "The Ingress object holds the rules. The controller does the routing.\n"
            "On EKS the AWS Load Balancer Controller creates an ALB.", 18, TEXT, align=LEFT)


def diagram_probes(d):
    s = d.canvas("Three probes, three effects")
    items = [("startupProbe", "Has the slow app started?", "Fails: container restarted.\nOthers wait until it passes.", ORANGE),
             ("readinessProbe", "Can it serve traffic now?", "Fails: removed from endpoints.\nNot restarted.", GREEN),
             ("livenessProbe", "Is it stuck?", "Fails: container restarted.", RED)]
    for i, (name, q, effect, color) in enumerate(items):
        x = 0.8 + i * 4.1
        d.box(s, x, 1.8, 3.7, 1.0, name, color, size=22)
        d.label(s, x, 2.9, 3.7, 0.6, q, 18, TEXT, True)
        d.label(s, x, 3.7, 3.7, 1.2, effect, 18, TEXT)
    d.label(s, 0.8, 5.3, 11.8, 1.2, "Keep liveness simple. Never make it depend on the database.\n"
            "Readiness plus rolling updates gives zero-downtime releases.", 20, NAVY, True)


def diagram_hpa(d):
    s = d.canvas("The autoscaling loop")
    steps = [("metrics-server", "CPU and memory per Pod", BLUE), ("HPA", "ceil(current x metric / target)", NAVY),
             ("Deployment", "replicas changed", GREEN), ("Scheduler", "needs node room", ORANGE)]
    w, gap = 2.6, 0.55
    x = 0.8
    for i, (name, sub, color) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.2, name, color, size=22)
        d.label(s, x - 0.2, 3.3, w + 0.4, 0.8, sub, 16)
        if i < 3:
            d.arrow(s, x + w, 2.6, x + w + gap, 2.6, MUTED, 4)
        x += w + gap
    d.label(s, 0.8, 4.7, 11.8, 1.6, "Pending Pods because nodes are full? Cluster Autoscaler or Karpenter adds nodes.\n"
            "No CPU request means no HPA: utilization is measured against the request.", 20, TEXT)


def diagram_chart(d):
    s = d.canvas("A Helm chart")
    d.box(s, 0.8, 1.6, 5.6, 4.7, "", PANEL, shape=RECT, line=BLUE)
    lines = ["journey-web/", "  Chart.yaml", "  values.yaml", "  values-dev.yaml", "  values-prod.yaml",
             "  templates/", "    _helpers.tpl", "    deployment.yaml", "    service.yaml", "    configmap.yaml",
             "    ingress.yaml", "    hpa.yaml", "    NOTES.txt"]
    for i, ln in enumerate(lines):
        d.label(s, 1.0, 1.7 + i * 0.35, 5.2, 0.35, ln, 15, NAVY if i == 0 else TEXT, i == 0, align=LEFT)
    d.box(s, 7.0, 1.7, 2.6, 0.9, "templates\n+ defaults", BLUE, size=18)
    d.box(s, 7.0, 3.1, 2.6, 0.9, "values-prod.yaml\n--set image.tag", ORANGE, size=16)
    d.box(s, 10.2, 2.4, 2.4, 1.2, "Kubernetes\nYAML", GREEN, size=20)
    d.arrow(s, 9.6, 2.15, 10.2, 2.8, MUTED, 3)
    d.arrow(s, 9.6, 3.55, 10.2, 3.2, MUTED, 3)
    d.label(s, 7.0, 4.4, 5.6, 1.6, "helm template   renders locally\nhelm upgrade --install   release\nhelm rollback   back to a revision",
            18, TEXT, align=LEFT)


def diagram_rbac(d):
    s = d.canvas("RBAC: who can do what")
    d.box(s, 0.8, 2.3, 2.6, 1.2, "ServiceAccount\nreader", NAVY, size=20)
    d.box(s, 4.3, 2.3, 2.6, 1.2, "RoleBinding", BLUE, size=22)
    d.box(s, 7.8, 2.3, 2.2, 1.2, "Role\npod-reader", BLUE, size=20)
    d.box(s, 10.6, 2.0, 2.1, 0.8, "get pods", GREEN, size=16)
    d.box(s, 10.6, 3.0, 2.1, 0.8, "list pods", GREEN, size=16)
    d.arrow(s, 3.4, 2.9, 4.3, 2.9, MUTED, 4)
    d.arrow(s, 6.9, 2.9, 7.8, 2.9, MUTED, 4)
    d.arrow(s, 10.0, 2.9, 10.6, 2.4, MUTED, 3)
    d.arrow(s, 10.0, 2.9, 10.6, 3.4, MUTED, 3)
    d.label(s, 0.8, 4.4, 11.8, 1.8, "kubectl auth can-i delete pods --as=system:serviceaccount:ns:reader   ->   no\n"
            "Permissions are additive. Nothing is allowed unless a rule says so.\n"
            "On EKS: IAM gets you in, RBAC decides what you can do.", 18, TEXT, align=LEFT)


def diagram_netpol(d):
    s = d.canvas("NetworkPolicy: default deny, explicit allows")
    d.box(s, 0.8, 2.3, 2.4, 1.2, "Ingress\ncontroller", NAVY, size=20)
    d.box(s, 4.6, 2.3, 2.4, 1.2, "web Pods", BLUE, size=22)
    d.box(s, 8.4, 2.3, 2.4, 1.2, "redis Pod", BLUE, size=22)
    d.arrow(s, 3.2, 2.9, 4.6, 2.9, GREEN, 5)
    d.arrow(s, 7.0, 2.9, 8.4, 2.9, GREEN, 5)
    d.box(s, 4.6, 4.5, 2.4, 0.9, "other Pod", MUTED, size=18)
    d.arrow(s, 5.8, 4.5, 8.4, 3.5, RED, 4)
    d.label(s, 5.5, 4.0, 3.0, 0.4, "blocked", 18, RED, True)
    d.label(s, 0.8, 5.7, 11.8, 1.0, "The CNI must enforce policies (Calico, Cilium, AWS VPC CNI with network policy).\n"
            "Egress policies must allow DNS (port 53), or names stop resolving.", 18, TEXT)


def diagram_triage(d):
    s = d.canvas("Troubleshooting order")
    steps = [("1 get", "status, READY, restarts"), ("2 describe", "Events at the bottom"),
             ("3 logs", "--previous after a crash"), ("4 events", "namespace timeline"),
             ("5 endpoints", "can traffic reach Pods?")]
    w, gap = 2.1, 0.35
    x = 0.8
    for i, (name, sub) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.0, name, BLUE if i < 4 else GREEN, size=20)
        d.label(s, x - 0.1, 3.1, w + 0.2, 0.8, sub, 14)
        if i < 4:
            d.arrow(s, x + w, 2.5, x + w + gap, 2.5, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 4.4, 11.8, 1.8, "Assess impact, collect evidence, find the cause, fix safely, verify, prevent.\n"
            "Roll back first when a release is the likely cause.\nChange one thing at a time.", 20, NAVY, True)


# --------------------------------------------------------------------- 26
def class26():
    d = Deck("Class 26: Ingress and probes")
    d.title_slide("Ingress and Probes", "Routing in, and health checks for every Pod",
                  "Class 26  |  Week 6 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Route outside traffic to Services with an Ingress",
        "Install an Ingress controller on kind",
        "Use readiness, liveness, and startup probes",
        "See what each probe does when it fails",
    ])
    diagram_ingress(d)
    d.code("An Ingress", """
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata: { name: web }
spec:
  ingressClassName: nginx
  rules:
    - host: web.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service: { name: web, port: { number: 80 } }
""", "An Ingress without a controller does nothing.", size=18)
    diagram_probes(d)
    d.picture("Readiness removes a Pod from traffic (animated)",
              gif_path("07-kubernetes/class-26-ingress-and-probes", "readiness.gif"),
              "Press F5 (slideshow) to play. A failing readiness probe does not restart the Pod.")
    d.code("Probes in a Deployment", """
readinessProbe:
  httpGet: { path: /health, port: http }
  initialDelaySeconds: 3
  periodSeconds: 5
livenessProbe:
  httpGet: { path: /health, port: http }
  initialDelaySeconds: 10
  periodSeconds: 10
  failureThreshold: 3
""", "Types: httpGet, tcpSocket, exec, grpc.", size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Ingress without a controller", "Install one and set ingressClassName"],
        ["Wrong Service name or port", "kubectl describe ingress"],
        ["Liveness checks the database", "Keep liveness local to the process"],
        ["No readiness probe", "Traffic reaches Pods that are not ready"],
        ["Liveness too early or strict", "initialDelaySeconds or a startup probe"],
    ], [0.45, 0.55], size=20)
    d.code("POC: install, route, break", """
kubectl apply -f https://kind.sigs.k8s.io/examples/ingress/deploy-ingress-nginx.yaml
kubectl apply -f web-probes.yaml -f ingress.yaml
curl -s -H "Host: web.local" http://localhost:8081/

# bad readiness path: new Pod 0/1, old Pods keep serving
kubectl patch deploy web --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/path","value":"/nope"}]'
kubectl get pods -l app=web
""", size=15)
    interview(d, [
        ["Readiness vs liveness?", "Readiness controls traffic. Liveness controls restarts"],
        ["Pods restart often, liveness calls the database?", "Liveness must not depend on dependencies. Use a local check, and readiness for dependencies"],
        ["A few 502s on every deploy?", "Add readiness, maxUnavailable 0, graceful shutdown, and a preStop delay"],
    ])
    d.bullets("Recap", [
        "Ingress = rules. Controller = the router. On EKS it becomes an ALB",
        "Readiness controls traffic, liveness restarts, startup protects slow starters",
        "Next class: resources, quotas, and HPA",
    ])
    return d.save(out("07-kubernetes/class-26-ingress-and-probes/slides/class-26-ingress-and-probes.pptx"))


# --------------------------------------------------------------------- 27
def class27():
    d = Deck("Class 27: Resources and HPA")
    d.title_slide("Resources, Quotas, and HPA", "Right-size apps and scale them with load",
                  "Class 27  |  Week 6 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Set requests and limits, and know QoS classes",
        "Use metrics-server and kubectl top",
        "Create an HPA and watch it scale",
        "Use LimitRange and ResourceQuota",
    ])
    d.table("Requests, limits, and QoS", ["Item", "Meaning"], [
        ["request", "Reserved. The scheduler uses it to place the Pod"],
        ["limit", "The cap. CPU is throttled. Memory over the limit is OOMKilled (137)"],
        ["Guaranteed", "Requests equal limits. Evicted last"],
        ["Burstable", "Some requests or limits"],
        ["BestEffort", "None set. Evicted first"],
    ], [0.25, 0.75], size=20)
    diagram_hpa(d)
    d.code("An HPA", """
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata: { name: web }
spec:
  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: web }
  minReplicas: 2
  maxReplicas: 8
  metrics:
    - type: Resource
      resource:
        name: cpu
        target: { type: Utilization, averageUtilization: 50 }
""", "desired = ceil(current x currentMetric / targetMetric)", size=18)
    d.picture("HPA under load (animated)",
              gif_path("07-kubernetes/class-27-resources-and-hpa", "hpa.gif"),
              "Press F5 (slideshow) to play. Scale-up is fast. Scale-down waits for a stabilization window.")
    d.table("Kinds of scaling", ["Tool", "Scales"], [
        ["HPA", "Pod count"],
        ["VPA", "Pod requests"],
        ["Cluster Autoscaler / Karpenter", "Nodes (Pending Pods trigger new nodes)"],
        ["KEDA", "Pods from events, such as SQS queue length"],
    ], [0.4, 0.6], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["No CPU request: HPA shows <unknown>", "Set requests"],
        ["replicas in YAML plus an HPA", "Remove replicas from the manifest"],
        ["Memory limit equal to typical use", "Add headroom for peaks"],
        ["Pods Pending after scale-up", "Add node capacity (Karpenter)"],
        ["minReplicas 1 for a critical service", "Use at least 2"],
    ], [0.45, 0.55], size=20)
    d.code("POC: load and scale", """
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl patch -n kube-system deployment metrics-server --type=json \\
  -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl apply -f web-hpa.yaml
for i in 1 2 3; do kubectl run load$i --image=busybox:1.36 --restart=Never -- \\
  /bin/sh -c "while true; do wget -q -O- http://web/ > /dev/null; done"; done
kubectl get hpa web -w
""", size=15)
    interview(d, [
        ["Requests vs limits?", "Requests are for scheduling. Limits are caps: throttled for CPU, OOMKilled for memory"],
        ["HPA scaled up but Pods are Pending?", "No node capacity. Add Cluster Autoscaler or Karpenter, or lower requests"],
        ["Latency is high at 40% CPU?", "CPU throttling from a low limit, a slow dependency, or too few replicas"],
    ])
    d.bullets("Recap", [
        "Requests schedule, limits cap. Memory over the limit means OOMKilled",
        "HPA scales on utilization of the request",
        "Node autoscalers add machines when Pods cannot be scheduled",
        "Next class: Helm",
    ])
    return d.save(out("07-kubernetes/class-27-resources-and-hpa/slides/class-27-resources-and-hpa.pptx"))


# --------------------------------------------------------------------- 28
def class28():
    d = Deck("Class 28: Helm basics")
    d.title_slide("Helm Basics", "The package manager for Kubernetes",
                  "Class 28  |  Week 6 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain charts, values, and releases",
        "Read and render a chart",
        "Install, upgrade, and roll back",
        "Use different values per environment",
    ])
    d.table("Concepts", ["Term", "Meaning"], [
        ["Chart", "Templates plus default values"],
        ["Values", "Settings you change per environment"],
        ["Release", "One installed instance with a revision history"],
        ["Repository", "Serves charts (including OCI registries such as ECR)"],
    ], [0.2, 0.8], size=22)
    diagram_chart(d)
    d.code("Templates", """
replicas: {{ .Values.replicaCount }}
image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
name: {{ include "journey-web.fullname" . }}
{{- if .Values.ingress.enabled }}
...
{{- end }}
resources:
  {{- toYaml .Values.resources | nindent 12 }}
""", "Go templates: .Values, .Release, .Chart, include, toYaml, nindent, required, sha256sum.", size=19)
    d.table("Commands", ["Command", "Use"], [
        ["helm lint ./chart", "Check the chart"],
        ["helm template rel ./chart -f values.yaml", "Render locally. Nothing is installed"],
        ["helm upgrade --install rel ./chart -n ns -f values-prod.yaml", "Install or upgrade (the CI command)"],
        ["helm list -A / helm history rel", "Releases / revisions"],
        ["helm rollback rel 2", "Back to revision 2"],
        ["helm upgrade ... --atomic --wait", "Roll back by itself when an upgrade fails"],
    ], [0.55, 0.45], size=17)
    d.code("One chart, many environments", """
helm upgrade --install web ./journey-web -n dev  -f values-dev.yaml
helm upgrade --install web ./journey-web -n prod -f values-prod.yaml --set image.tag=1.4.2

# config change restarts the Pods through a hash annotation
checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
""", "Later files and --set override earlier ones.", size=17)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Indentation errors in templates", "nindent, and run helm template"],
        ["Secrets in values.yaml", "External secrets or encrypted values"],
        ["image.tag: latest", "Pin a tag, set it from CI"],
        ["Changing selector labels", "They are immutable. Keep them stable"],
        ["Editing live objects", "The next upgrade overwrites the change"],
    ], [0.45, 0.55], size=20)
    d.code("POC: install, upgrade, break, roll back", """
helm lint ./journey-web ; helm template web ./journey-web | head -n 40
helm install web ./journey-web -n helm-lab --create-namespace
helm upgrade --install web ./journey-web -n helm-lab -f journey-web/values-dev.yaml
helm upgrade web ./journey-web -n helm-lab --set image.tag=nope --atomic --timeout 45s
helm history web -n helm-lab
helm rollback web 2 -n helm-lab
""", size=16)
    interview(d, [
        ["Chart vs release vs values?", "Chart: package. Release: installed instance. Values: per-environment settings"],
        ["Upgrade fails with field is immutable?", "A field such as the Deployment selector cannot change. Keep selector labels stable"],
        ["Helm in a pipeline?", "Lint, render, validate, scan, then helm upgrade --install --atomic, or commit the new tag for Argo CD"],
    ])
    d.bullets("Recap", [
        "Chart + values = release. upgrade --install is the standard command",
        "helm template and lint check your work before a cluster sees it",
        "Argo CD deploys charts from Git in Week 11",
        "Next class: RBAC and NetworkPolicy",
    ])
    return d.save(out("07-kubernetes/class-28-helm-basics/slides/class-28-helm-basics.pptx"))


# --------------------------------------------------------------------- 29
def class29():
    d = Deck("Class 29: RBAC and NetworkPolicy")
    d.title_slide("RBAC and NetworkPolicy", "Least privilege for people and for traffic",
                  "Class 29  |  Week 6 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Give a ServiceAccount only the permissions it needs",
        "Test permissions with kubectl auth can-i",
        "Lock down Pod traffic with default deny",
        "Know what NetworkPolicy needs from the CNI",
    ])
    diagram_rbac(d)
    d.table("RBAC objects", ["Object", "Meaning"], [
        ["Role / ClusterRole", "Permissions in a namespace / cluster-wide"],
        ["RoleBinding / ClusterRoleBinding", "Give a role to users, groups, or ServiceAccounts"],
        ["ServiceAccount", "An identity for Pods and tools"],
    ], [0.4, 0.6], size=22)
    d.code("A Role and a binding", """
kind: Role
metadata: { name: pod-reader, namespace: journey }
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
---
kind: RoleBinding
metadata: { name: reader-binding, namespace: journey }
subjects: [{ kind: ServiceAccount, name: reader, namespace: journey }]
roleRef: { kind: Role, name: pod-reader, apiGroup: rbac.authorization.k8s.io }
""", size=16)
    d.bullets("RBAC rules of thumb", [
        "Least privilege: only the verbs and resources needed",
        "Namespaced Roles over ClusterRoles. No wildcards",
        "Never give cluster-admin to apps or CI",
        "Reading Secrets equals reading their values",
        "One ServiceAccount per app. No token if the Pod does not call the API",
    ], size=24)
    diagram_netpol(d)
    d.code("Default deny, then allow", """
kind: NetworkPolicy
metadata: { name: default-deny-ingress, namespace: journey }
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
---
kind: NetworkPolicy
metadata: { name: allow-redis-from-web, namespace: journey }
spec:
  podSelector: { matchLabels: { app: redis } }
  ingress:
    - from: [{ podSelector: { matchLabels: { app: web } } }]
      ports: [{ protocol: TCP, port: 6379 }]
""", size=15)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["cluster-admin for apps or CI", "A narrow Role in the needed namespace"],
        ["The default ServiceAccount", "Create one per app"],
        ["Policy on a CNI that does not enforce it", "Test it. Use Calico, Cilium, or the AWS VPC CNI"],
        ["Default deny blocks DNS and the ingress controller", "Add explicit allows"],
        ["Mixing up RBAC and NetworkPolicy", "API access versus Pod traffic"],
    ], [0.45, 0.55], size=19)
    d.code("POC: test it", """
SA=system:serviceaccount:secure-lab:reader
kubectl auth can-i list pods   -n secure-lab --as=$SA      # yes
kubectl auth can-i delete pods -n secure-lab --as=$SA      # no
kubectl auth can-i get secrets -n secure-lab --as=$SA      # no

kubectl apply -f netpol-policies.yaml
kubectl run tmp -n secure-lab --rm -it --restart=Never --image=curlimages/curl -- curl -s -m 5 http://web/   # blocked
""", size=16)
    interview(d, [
        ["Role vs ClusterRole?", "Namespaced permissions vs cluster-wide or cluster-scoped resources"],
        ["CI deploys with cluster-admin?", "Use a narrow Role with short-lived credentials. With GitOps the cluster pulls, so CI needs no access"],
        ["Attacker has a shell in a Pod?", "Non-root, read-only filesystem, no token, NetworkPolicy, limited egress, monitoring, fast patching"],
    ])
    d.bullets("Recap", [
        "Role + RoleBinding: specific verbs on specific resources. Test with can-i",
        "NetworkPolicy: default deny, then explicit allows. Allow DNS for egress",
        "On EKS: IAM gets you in, RBAC decides what you can do",
        "Next class: the troubleshooting lab",
    ])
    return d.save(out("07-kubernetes/class-29-rbac-and-networkpolicy/slides/class-29-rbac-and-networkpolicy.pptx"))


# --------------------------------------------------------------------- 30
def class30():
    d = Deck("Class 30: Troubleshooting lab")
    d.title_slide("Kubernetes Troubleshooting Lab", "Pending, CrashLoop, OOMKilled, 503, and more",
                  "Class 30  |  Week 6 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Revise Week 6",
        "Use one method for every failure",
        "Fix seven broken workloads with get, describe, logs, events",
        "Write the cause and the prevention for each",
    ])
    d.table("Week 6 revision", ["Class", "You should be able to"], [
        ["26", "Route with an Ingress. Readiness vs liveness"],
        ["27", "Requests, limits, kubectl top, HPA"],
        ["28", "Install, upgrade, roll back with Helm"],
        ["29", "Test RBAC, write default-deny NetworkPolicies"],
    ], [0.12, 0.88], size=20)
    diagram_triage(d)
    d.table("Status to cause", ["You see", "Usual cause"], [
        ["Pending", "No node fits: resources, taints, selectors, or an unbound PVC"],
        ["ImagePullBackOff", "Wrong image or tag, or no registry access"],
        ["CrashLoopBackOff", "The container exits: config, command, dependency (logs --previous)"],
        ["OOMKilled, exit 137", "Memory limit too low or a leak"],
        ["CreateContainerConfigError", "Missing ConfigMap, Secret, or key"],
        ["Running, READY 0/1", "Readiness probe fails"],
        ["503 through the Ingress", "No ready endpoints, wrong selector, or slow backend"],
    ], [0.3, 0.7], size=17)
    d.table("Exit codes", ["Code", "Meaning"], [
        ["0", "Ended normally (a long-running app should not)"],
        ["1", "General application error"],
        ["137", "SIGKILL: out of memory, or killed after a failed stop"],
        ["139", "Segmentation fault"],
        ["143", "SIGTERM: a normal stop"],
    ], [0.15, 0.85], size=22)
    d.table("The seven cases", ["Deployment", "Symptom"], [
        ["lab-pending", "Pending: asks for 100Gi memory"],
        ["lab-imagepull", "ImagePullBackOff: tag does not exist"],
        ["lab-crashloop", "CrashLoopBackOff: DATABASE_URL not set"],
        ["lab-oom", "OOMKilled: 64Mi limit"],
        ["lab-web", "503: Service selector typo"],
        ["lab-ready", "0/1 Ready: wrong probe path"],
        ["lab-config", "CreateContainerConfigError: ConfigMap missing"],
    ], [0.3, 0.7], size=19)
    d.code("The lab", """
kubectl apply -f broken/00-namespace.yaml ; kubectl apply -f broken/
./triage.sh lab

kubectl get pods -n lab
kubectl describe pod NAME -n lab | tail -n 20
kubectl logs NAME -n lab --previous
kubectl get events -n lab --sort-by=.lastTimestamp | tail -n 20
kubectl get svc,endpoints,ingress -n lab
""", "For each: what I see, evidence, cause, fix, prevention. Fix in YAML, then verify.", size=17)
    d.bullets("What good looks like", [
        "Always get, then describe, then logs",
        "Change one thing at a time and verify",
        "State the cause in one sentence and the prevention",
        "Roll back first when a release is the likely cause",
        "Fix in YAML, never with ad-hoc edits",
    ], size=24)
    interview(d, [
        ["Pod is Pending?", "describe pod events: resources, taints, selectors, PVC"],
        ["503 after a release?", "Trace Ingress, Service, endpoints, Pods, readiness. Roll back first, then root cause"],
        ["A worker node fails?", "NotReady, Pods rescheduled after the timeout, check capacity and PDBs, cordon and drain, replace the node"],
    ])
    d.bullets("Recap and next week", [
        "Status plus events plus logs explain almost every failure",
        "Week 7: AWS (IAM, VPC, EC2, ALB, S3, RDS, cost)",
        "Update your portfolio repo: Helm chart, policies, and your lab notes",
    ])
    return d.save(out("07-kubernetes/class-30-troubleshooting-lab/slides/class-30-troubleshooting-lab.pptx"))


if __name__ == "__main__":
    gifs_k8s2.readiness_gif(gif_path("07-kubernetes/class-26-ingress-and-probes", "readiness.gif"))
    gifs_k8s2.hpa_gif(gif_path("07-kubernetes/class-27-resources-and-hpa", "hpa.gif"))
    warnings = []
    for fn in (class26, class27, class28, class29, class30):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)
