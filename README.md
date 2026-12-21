# End-to-End CI/CD Pipeline with Jenkins, Docker & Kubernetes

## Project Overview

An end-to-end CI/CD pipeline for a containerized Flask web application, designed to automate software testing, code quality analysis, security scanning, image publishing and Kubernetes deployment.

The project demonstrates the complete software delivery lifecycle, from a developer's Git push to an automatically deployed application, including rollout verification and automatic rollback.

## Key Features

- Automated pipeline execution through GitHub SCM polling.
- Dedicated containerized Jenkins controller and agent.
- Automated code quality checks using Ruff.
- Unit testing with Pytest and a minimum coverage threshold of 90%.
- Automated test, coverage and security reporting.
- Docker image building and versioned image tagging.
- Container vulnerability scanning using Trivy.
- Automated image publishing to Docker Hub.
- Automated Kubernetes deployment with three replicas.
- Readiness and liveness probes.
- Rolling updates and automated rollout verification.
- Automatic rollback to the previous working revision.
- Kubernetes authentication and namespace-scoped RBAC.

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Flask, Gunicorn |
| Version Control | Git, GitHub |
| CI/CD | Jenkins |
| Code Quality | Ruff |
| Testing | Pytest, Pytest-cov |
| Containerization | Docker, Docker Compose |
| Container Registry | Docker Hub |
| Security | Trivy, Kubernetes RBAC |
| Container Orchestration | Kubernetes, Minikube |

## System Architecture

![End-to-End CI/CD Pipeline Architecture](docs/images/architecture.png)

The architecture illustrates the complete CI/CD workflow, from source
code management to automated Kubernetes deployment.

Jenkins automatically detects GitHub commits, executes code quality
checks and unit tests, builds the Docker image, scans it for
vulnerabilities using Trivy, and publishes it to Docker Hub.

After publishing the image, Jenkins updates the Deployment through
the Kubernetes API. Kubernetes pulls the new image and performs
a rolling update across three application replicas.

If rollout verification fails, Jenkins automatically restores
the previous working Deployment revision.

## Project Demonstration

### Successful CI/CD Pipeline

![Jenkins Pipeline](docs/images/jenkins-pipeline.png)

### Application Version 2.0.0

![Flask Application](docs/images/application-v2.png)

## CI/CD Pipeline

| Stage | Description |
|---|---|
| Initialize | Prepare the Jenkins execution environment |
| Checkout | Retrieve source code from GitHub |
| Install Dependencies | Prepare the Python environment |
| Code Quality | Validate code using Ruff |
| Unit Tests | Execute tests and generate coverage reports |
| Docker Build | Build a versioned Docker image |
| Security Scan | Scan the image using Trivy |
| Publish Image | Push the validated image to Docker Hub |
| Deploy to Kubernetes | Deploy the newly published image |
| Verify Rollout | Verify application availability and trigger rollback if necessary |

## Repository Structure

```text
jenkins-cicd-project/
├── app/
│   ├── templates/
│   ├── __init__.py
│   └── app.py
├── tests/
│   └── test_app.py
├── infrastructure/
│   └── jenkins/
│       ├── agent/
│       │   └── Dockerfile
│       ├── pipelines/
│       ├── compose.yaml
│       └── .env.example
├── k8s/
│   ├── rbac/
│   │   ├── serviceaccount.yaml
│   │   ├── role.yaml
│   │   └── rolebinding.yaml
│   ├── namespace.yaml
│   ├── deployment.yaml
│   └── service.yaml
├── docs/
│   ├── images/
│   │   ├── architecture.png
│   │   ├── jenkins-pipeline.png
│   │   └── application-v2.png
│   ├── jenkins-setup.md
│   └── kubernetes-setup.md
├── Dockerfile
├── Jenkinsfile
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── .gitignore
├── .dockerignore
└── README.md
```
## Run the Application with Docker

Pull the application image:

```bash
docker pull inesjbr/jenkins-cicd-app:1.0.0
```

Run the container:

```bash
docker run -d --name cicd-app -p 8081:5000 \
    inesjbr/jenkins-cicd-app:1.0.0
```

- Application: http://localhost:8081
- Health endpoint: http://localhost:8081/health

Stop and remove the container:

```bash
docker rm -f cicd-app
```

## Access the Kubernetes Application

After successful deployment through Jenkins, verify the Kubernetes resources:

```bash
kubectl get deployments,pods,services -n jenkins-cicd
```

Access the application using port forwarding:

```bash
kubectl port-forward svc/flask-service 8081:80 \
    -n jenkins-cicd
```

Test the health endpoint:

```bash
curl http://localhost:8081/health
```

## Security Practices

- Jenkins credentials management for sensitive information.
- Dedicated Kubernetes ServiceAccount.
- Namespace-scoped RBAC permissions.
- TLS verification for Kubernetes API communication.
- Non-root application container.
- Automated container vulnerability scanning.
- Security gate blocking fixable HIGH and CRITICAL vulnerabilities.
- Sensitive configuration files excluded from version control.

## Validation Results

| Test Scenario | Result |
|---|---|
| Automatic pipeline triggering | Passed |
| Code quality failure detection | Passed |
| Unit test failure detection | Passed |
| Coverage threshold enforcement | Passed |
| Container security gate | Passed |
| Docker image publishing | Passed |
| Automated Kubernetes deployment | Passed |
| Rolling update | Passed |
| Automatic rollback | Passed |
| Application release from V1 to V2 | Passed |
| Application health endpoint | Passed |

## Automatic Rollback

Before deploying a new application version, Jenkins records the current working Deployment revision.

If the new deployment fails rollout verification, Jenkins restores the previous revision and verifies its availability.

This mechanism was successfully tested by deploying a nonexistent Docker image tag. Kubernetes recovered all three replicas, and Jenkins correctly reported the failed release.

## Documentation

- [Jenkins Infrastructure and CI Setup](docs/jenkins-setup.md)
- [Kubernetes Configuration and CD Setup](docs/kubernetes-setup.md)

## Project Roadmap

- [x] Phase 1: Application Development
- [x] Phase 2: Docker Containerization
- [x] Phase 3: Jenkins Infrastructure
- [x] Phase 4: Continuous Integration
- [x] Phase 5: Continuous Deployment
- [x] Phase 6: Core Validation and Documentation

## Limitations and Future Improvements

- Single-node Minikube environment rather than a production Kubernetes cluster.
- SCM polling instead of public GitHub webhooks.
- Manual renewal of temporary Kubernetes authentication tokens.
- Additional Pod self-healing, scaling and load-balancing tests.
- Infrastructure provisioning with Terraform.
- Monitoring with Prometheus and Grafana.
- Cloud deployment using Amazon EKS.

## Author

**Ines Jabri**

Engineering Student — Télécom SudParis & SUP'COM

Interests: Cloud Computing, DevOps and Kubernetes.



