# End-to-End CI/CD Pipeline

## Project Overview

An automated CI/CD pipeline for a Flask web application
using Jenkins, Docker and Kubernetes.

## Technology Stack

- Python / Flask
- Git / GitHub
- Jenkins
- Pytest
- Ruff
- Docker
- Docker Hub
- Trivy
- Kubernetes / Minikube

## Project Roadmap

- [x] Phase 1: Application Development
- [x] Phase 2: Containerization
- [x] Phase 3: Jenkins Setup
- [x] Phase 4: Continuous Integration
- [ ] Phase 5: Continuous Deployment
- [ ] Phase 6: Validation and Documentation

## Run with Docker

Pull the application image:

```bash
docker pull inesjbr/jenkins-cicd-app:1.0.0
```

Run the container:

```bash
docker run -d --name cicd-app -p 8080:5000 \
  inesjbr/jenkins-cicd-app:1.0.0
```

Application: http://localhost:8080

Health endpoint: http://localhost:8080/health

## Author

Ines Jabri