# POC 27: Metrics, a quota, and autoscaling under load

**Goal:** Install metrics-server on kind, watch an HPA add Pods when load rises and remove them later, and see a ResourceQuota stop over-use.
**Time:** 30 min
**Track:** Local (kind). Cost: free. Give Docker Desktop at least 4 GB of memory.

Files: [web-hpa.yaml](web-hpa.yaml) and [limits-and-quota.yaml](limits-and-quota.yaml).

## Part A: install metrics-server

Check the [metrics-server README](https://github.com/kubernetes-sigs/metrics-server) for the current manifest. At the time of writing:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
# kind's kubelets use self-signed certificates, so allow that for this lab only
kubectl patch -n kube-system deployment metrics-server --type=json \
  -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl rollout status -n kube-system deploy/metrics-server
sleep 30
kubectl top nodes
kubectl top pods -A | head -n 8
```

Expected: CPU and memory numbers. `--kubelet-insecure-tls` is acceptable on a laptop cluster, never in production.

## Part B: deploy with an HPA

```bash
docker build -t devops-sample:1.0 ../../../06-docker/sample-app
kind load docker-image devops-sample:1.0 --name devops
kubectl apply -f web-hpa.yaml
kubectl get deploy,hpa,pods
```

Expected: 2 Pods (`minReplicas`), and the HPA shows `cpu: <some>%/50%`. If it shows `<unknown>`, wait a minute for metrics.

Note that the Deployment has no `replicas:` field. The HPA owns the count.

## Part C: generate load

In one terminal, watch:

```bash
kubectl get hpa web -w
```

In a second terminal, start load generators that call the Service in a loop:

```bash
for i in 1 2 3; do
  kubectl run load$i --image=busybox:1.36 --restart=Never -- \
    /bin/sh -c "while true; do wget -q -O- http://web/ > /dev/null; done"
done
kubectl get pods -l app=web -w
```

Expected within one to three minutes: CPU rises above 50 percent, the HPA raises replicas (up to 8), and new Pods appear. If your machine is fast and CPU stays low, add more load pods (`load4`, `load5`).

```bash
kubectl top pods -l app=web
kubectl describe hpa web | tail -n 15
```

Read the **Events**: `SuccessfulRescale` with the reason.

## Part D: remove the load and watch it scale down

```bash
kubectl delete pod load1 load2 load3 load4 load5 --ignore-not-found
kubectl get hpa web -w
```

Expected: after the stabilization window (60 seconds here, 5 minutes by default) replicas return to 2.

## Part E: limits and quota

```bash
kubectl apply -f limits-and-quota.yaml
kubectl describe quota team-quota -n quota-lab
kubectl run big -n quota-lab --image=nginx:1.27 --restart=Never
kubectl get pod big -n quota-lab -o jsonpath='{.spec.containers[0].resources}{"\n"}'
```

Expected: the Pod got the default requests and limits from the LimitRange. Now exceed the quota:

```bash
kubectl create deployment many -n quota-lab --image=nginx:1.27 --replicas=6
kubectl get pods -n quota-lab
kubectl describe rs -n quota-lab | grep -iE "forbidden|exceeded" | head -n 3
```

Expected: only a few Pods run (the quota allows 4 Pods in total), and the ReplicaSet events say `exceeded quota`.

## Part F: OOMKilled

```bash
kubectl run oom --restart=Never --image=python:3.12-slim --overrides='
{"spec":{"containers":[{"name":"oom","image":"python:3.12-slim","command":["python","-c","x=bytearray(200*1024*1024)"],
"resources":{"limits":{"memory":"50Mi"}}}]}}'
sleep 15
kubectl get pod oom
kubectl describe pod oom | grep -iE "OOMKilled|Reason|Exit Code"
kubectl delete pod oom
```

Expected: `OOMKilled`, exit code 137.

## Verify

- `kubectl top` shows numbers, and the HPA scaled up under load and down afterward.
- The quota blocked extra Pods, and the LimitRange added defaults.
- You saw OOMKilled and explained exit code 137.

## Cleanup

```bash
kubectl delete -f web-hpa.yaml
kubectl delete -f limits-and-quota.yaml
kubectl delete pod load1 load2 load3 load4 load5 --ignore-not-found
```
