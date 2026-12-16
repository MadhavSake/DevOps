# Interview questions: Class 23 (Services and DNS)

## 🟢 Basic

<details>
<summary>1. What is a Kubernetes Service and why do we need one?</summary>

A stable virtual IP and DNS name in front of a changing set of Pods, selected by labels. Pod IPs change when Pods are replaced, so clients call the Service instead.
</details>

<details>
<summary>2. What are the Service types?</summary>

ClusterIP (internal, default), NodePort (a port on every node), LoadBalancer (a cloud load balancer), and ExternalName (a DNS alias).
</details>

<details>
<summary>3. How do Pods find a Service?</summary>

Through cluster DNS: `<service>.<namespace>.svc.cluster.local`, or just `<service>` inside the same namespace.
</details>

<details>
<summary>4. What is the difference between `port` and `targetPort`?</summary>

`port` is the port exposed by the Service. `targetPort` is the container port that traffic is forwarded to.
</details>

## 🟡 Practical

<details>
<summary>5. How does a Service know which Pods to send traffic to?</summary>

The `selector` matches Pod labels. Kubernetes keeps EndpointSlices with the IPs of matching Pods that are Ready, and kube-proxy routes traffic to them.
</details>

<details>
<summary>6. How do you test a Service from inside the cluster?</summary>

Start a temporary Pod (`kubectl run tmp --rm -it --image=curlimages/curl -- sh`) and call `curl http://service-name`, and use `nslookup` for DNS.
</details>

<details>
<summary>7. How does a LoadBalancer Service work on AWS?</summary>

The cloud controller (or the AWS Load Balancer Controller) creates an AWS load balancer (NLB, or an ALB for Ingress) and registers the nodes or Pods as targets. The external address appears in the Service status.
</details>

## 🔴 Scenario

<details>
<summary>8. A Service returns errors, and `kubectl get endpoints` shows `<none>`. What is wrong?</summary>

No Ready Pod matches the Service selector. Compare the selector with the Pod labels (`kubectl get pods --show-labels`), check that Pods are Running and Ready, and check the namespace. Fix the labels or selector, or the failing readiness.

**Interviewer looks for:** the endpoints check and the label mismatch.
</details>

<details>
<summary>9. Endpoints exist, but connections are refused. What do you check?</summary>

`targetPort` against the port the app listens on, whether the app binds to `0.0.0.0` and not `127.0.0.1`, and whether a NetworkPolicy blocks the traffic. Test directly against a Pod IP and port to separate the Service from the app.

**Interviewer looks for:** isolating the layer: Service, Pod, app, or policy.
</details>

<details>
<summary>10. Why is a ClusterIP not pingable?</summary>

It is a virtual IP implemented by kube-proxy rules for specific protocols and ports, not an interface that answers ICMP. TCP to the Service port works.
</details>
