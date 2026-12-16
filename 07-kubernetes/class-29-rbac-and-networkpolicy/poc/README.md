# POC 29: Least privilege with RBAC and NetworkPolicy

**Goal:** Give a ServiceAccount read-only access to Pods and prove it cannot do more. Then lock down Pod-to-Pod traffic with a default-deny policy and explicit allows.
**Time:** 30 min
**Track:** Local (kind). Cost: free.

Files: [rbac.yaml](rbac.yaml), [netpol-app.yaml](netpol-app.yaml), [netpol-policies.yaml](netpol-policies.yaml), [kind-calico.yaml](kind-calico.yaml).

## Part A: RBAC

```bash
kubectl config current-context
kubectl apply -f rbac.yaml
```

Test what the ServiceAccount `reader` may do:

```bash
SA=system:serviceaccount:secure-lab:reader
kubectl auth can-i list pods     -n secure-lab --as=$SA      # yes
kubectl auth can-i get pods/log  -n secure-lab --as=$SA      # yes
kubectl auth can-i delete pods   -n secure-lab --as=$SA      # no
kubectl auth can-i get secrets   -n secure-lab --as=$SA      # no
kubectl auth can-i list pods     -n default    --as=$SA      # no: the Role is only for secure-lab
kubectl auth can-i --list        -n secure-lab --as=$SA
```

Expected: `yes`, `yes`, then `no` for the rest.

Use the identity for real. Impersonate it with kubectl:

```bash
kubectl get pods -n secure-lab --as=$SA
kubectl delete pod nothing -n secure-lab --as=$SA      # Forbidden
kubectl get secrets -n secure-lab --as=$SA             # Forbidden
```

Now widen it by mistake and see the difference:

```bash
kubectl create rolebinding oops --clusterrole=admin --serviceaccount=secure-lab:reader -n secure-lab
kubectl auth can-i get secrets -n secure-lab --as=$SA      # yes now
kubectl delete rolebinding oops -n secure-lab
kubectl auth can-i get secrets -n secure-lab --as=$SA      # no again
```

List who has access to Secrets in your cluster (read the output, you will find many system roles):

```bash
kubectl get clusterrolebindings -o wide | head -n 15
kubectl get rolebindings -A | head -n 10
```

## Part B: NetworkPolicy app

```bash
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
kubectl apply -f netpol-app.yaml
kubectl rollout status deploy/web -n secure-lab
kubectl rollout status deploy/redis -n secure-lab
```

Check that everything talks before any policy exists:

```bash
kubectl run tmp -n secure-lab --rm -it --restart=Never --image=curlimages/curl -- curl -s -m 5 http://web/
kubectl run tmpredis -n secure-lab --rm -it --restart=Never --image=redis:7-alpine -- redis-cli -h redis ping
```

Expected: the JSON from the app (with `hits`), and `PONG`.

## Part C: default deny, then explicit allows

```bash
kubectl apply -f netpol-policies.yaml
kubectl get networkpolicy -n secure-lab
```

Test (each should behave as noted):

```bash
# 1. a Pod with no label cannot reach web
kubectl run tmp -n secure-lab --rm -it --restart=Never --image=curlimages/curl -- curl -s -m 5 http://web/ || echo "BLOCKED (expected)"

# 2. a Pod labelled role=tester can reach web
kubectl run tmp -n secure-lab --rm -it --restart=Never --labels=role=tester --image=curlimages/curl -- curl -s -m 5 http://web/

# 3. a tester cannot reach redis directly
kubectl run tmp -n secure-lab --rm -it --restart=Never --labels=role=tester --image=redis:7-alpine -- redis-cli -h redis ping || echo "BLOCKED (expected)"

# 4. web still reaches redis, so the hit counter works
kubectl run tmp -n secure-lab --rm -it --restart=Never --labels=role=tester --image=curlimages/curl -- curl -s -m 5 http://web/
```

Expected: step 1 times out, step 2 works, step 3 times out, step 4 shows `hits` increasing.

**If step 1 still works,** your cluster's network plugin does not enforce NetworkPolicy (the policy exists but does nothing). Use the Calico option below.

### Calico option (only if policies are not enforced)

```bash
kind create cluster --config kind-calico.yaml
# install Calico: copy the current command from https://docs.tigera.io/calico/latest/getting-started/kubernetes/kind
kubectl get pods -n kube-system -w        # wait until the calico pods are Running
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name netpol
```

Then repeat Parts B and C on this cluster. Delete it afterward with `kind delete cluster --name netpol` and switch back with `kubectl config use-context kind-devops`.

## Part D: read the policies like an attacker would

For each policy, write one sentence: what is blocked, what is allowed. Then answer: if an attacker gets into the `web` Pod, what can they reach? (Redis on 6379, and everything else in the namespace is still reachable on egress, because we did not restrict egress.) What would you add? (An egress policy that allows only DNS and Redis.)

## Verify

- `reader` can list Pods in `secure-lab`, and nothing else.
- With the policies, only `web` can reach Redis, and only the ingress controller or `role=tester` Pods can reach `web`.
- You can state whether your CNI enforces policies.

## Cleanup

```bash
kubectl delete -f netpol-policies.yaml -f netpol-app.yaml -f rbac.yaml
kind delete cluster --name netpol 2>/dev/null || true
```
