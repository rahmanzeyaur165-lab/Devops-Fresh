\# Task 3 - Kubernetes High Availability



\## Project Overview

This project demonstrates Kubernetes-based high availability for the Smart Incident Management Platform.



\## Architecture

\- Kubernetes Deployment manages application Pods.

\- Two minimum replicas provide application redundancy.

\- RollingUpdate strategy uses maxSurge: 1 and maxUnavailable: 0.

\- Readiness and liveness probes monitor application health.

\- ClusterIP Service distributes traffic across ready Pods.

\- Horizontal Pod Autoscaler (HPA) scales replicas based on CPU utilization.



\## Kubernetes Configuration

\- Namespace: task3-ha

\- Deployment: incident-management

\- Service: incident-management

\- Minimum replicas: 2

\- Maximum replicas: 5

\- CPU scaling target: 60%



\## Deployment Commands

```powershell

kubectl create namespace task3-ha

kubectl apply -f deployment.yaml

kubectl apply -f service.yaml

kubectl apply -f hpa.yaml

```



\## Verification Commands

```powershell

kubectl get pods -n task3-ha

kubectl get svc -n task3-ha

kubectl get hpa -n task3-ha

kubectl top pods -n task3-ha

```



\## Practical Tests Completed

1\. Self-healing: Deleted an application Pod and verified Kubernetes created a replacement.

2\. Autoscaling: Generated HTTP load and observed HPA scale the application from 2 to 5 replicas.

3\. Load cleanup: Removed the temporary load-generator Pod.

4\. Rolling update: Restarted the Deployment and verified successful rollout.

5\. Service verification: Confirmed Service endpoints connected to healthy application Pods.

6\. HTTP test: Received the expected application response through the Kubernetes Service.



\## Test Results

\- Application Pods: 5/5 Ready after rolling update.

\- HPA: CPU utilization returned to 2%, with 3 replicas at final verification.

\- Service HTTP response: Successful.

\- Rolling update: Successfully rolled out.



\## Lab Limitations

\- This lab uses a single-node Docker Desktop Kubernetes cluster.

\- Multiple Pods provide application-level redundancy, but do not provide node-level high availability.

\- Actual production zero-downtime traffic continuity was not independently measured.

\- Metrics Server uses --kubelet-insecure-tls as a local Docker Desktop lab workaround. Do not use this TLS workaround in production.



\## Conclusion

This project demonstrates Kubernetes self-healing, service-based traffic distribution, CPU-based horizontal scaling, and rolling updates for application availability.

