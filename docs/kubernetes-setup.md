# Kubernetes Setup

## Local Kubernetes Cluster

- Platform: Minikube
- Driver: Docker
- Kubernetes version: v1.37.0
- Container runtime: containerd
- Cluster topology: Single node

## Start the Cluster

    minikube start --driver=docker
    minikube status
    kubectl get nodes

## Kubernetes Manifests

### Namespace

File: k8s/namespace.yaml

A dedicated namespace named jenkins-cicd logically
separates application resources from other projects.

### Deployment

File: k8s/deployment.yaml

- Deployment name: flask-app
- Namespace: jenkins-cicd
- Initial replicas: 1
- Container name: flask
- Container port: 5000
- Application label: app=flask-app
- Image registry: Docker Hub

The deployment references a versioned Docker image
published by the Jenkins CI pipeline.

## Manifest Validation

    kubectl apply --dry-run=server -f k8s/namespace.yaml
    kubectl apply --dry-run=client -f k8s/deployment.yaml

The manifests are initially validated without creating
Kubernetes resources.

## Application Replication

The Deployment maintains three application Pods using
a ReplicaSet.

Horizontal scaling provides application-level redundancy.

Kubernetes automatically replaces deleted Pods to maintain
the desired number of replicas.

Since the cluster contains a single node, this configuration
does not provide node-level high availability.

## Application Networking

File: k8s/service.yaml

- Service name: flask-service
- Namespace: jenkins-cicd
- Service type: ClusterIP
- Service port: 80
- Target port: 5000
- Protocol: TCP
- Selector: app=flask-app

The Service provides a stable internal network endpoint
and distributes traffic between eligible application Pods.

Local application access will be provided through
kubectl port-forward.

### Validation

    kubectl apply --dry-run=client -f k8s/service.yaml

## Application Health Monitoring

The Deployment uses HTTP readiness and liveness probes
to monitor the Flask application through /health on port 5000.

### Readiness Probe

- Initial delay: 3 seconds
- Check interval: 5 seconds
- Timeout: 2 seconds
- Failure threshold: 3

Unready Pods are excluded from normal Service traffic.

### Liveness Probe

- Initial delay: 10 seconds
- Check interval: 10 seconds
- Timeout: 2 seconds
- Failure threshold: 3

Repeated liveness failures trigger a container restart.

Both probes reuse the application's existing health endpoint.
A startup probe is not configured because the application
has a short startup time.