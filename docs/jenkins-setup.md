# Jenkins Setup

## Architecture

- Jenkins LTS with Java 21
- Docker Compose
- Persistent volume: jenkins_home
- Dedicated network: jenkins-network
- Web interface: localhost:8080

## Start Jenkins

```bash
cd infrastructure/jenkins
docker compose up -d
```

## Installed Plugins

- Pipeline
- Git
- GitHub
- Credentials
- Credentials Binding
- JUnit

## Persistence Validation

The Jenkins controller was removed and recreated.

The following data was successfully preserved:

- Administrator account
- Installed plugins
- Jenkins configuration

The named volume separates the container lifecycle
from the data lifecycle.

## Jenkins Agent Configuration

Before starting the Jenkins agent:

1. Register a permanent agent named `cicd-agent` in Jenkins.
2. Select the inbound agent launch method.
3. Retrieve the agent authentication secret.
4. Configure the environment variables.

```bash
cd infrastructure/jenkins
cp .env.example .env
chmod 600 .env
```

Retrieve the Docker socket group ID:

```bash
stat -c '%g' /var/run/docker.sock
```

Update `.env` with the agent secret and Docker group ID.

Start the controller and agent:

```bash
docker compose up -d --build
```

Never commit the `.env` file containing actual secrets.

Note: Docker socket access grants powerful host-level
privileges. This configuration is intended for a trusted
local development environment.

## Jenkins Agent Validation

The custom Jenkins agent is connected to the controller
using Jenkins Remoting over WebSocket.

### Agent Configuration

- Node name: cicd-agent
- Labels: docker linux cicd
- Executors: 1
- Controller executors: 0
- Remote root directory: /home/jenkins/agent
- Connection method: Inbound agent over WebSocket

### Installed Tools

- Java 21
- Git 2.47.3
- Python 3.14.11
- Docker CLI 29.10.2
- Trivy 0.77.0
- kubectl v1.37.0

### Validation Pipeline

The validation pipeline is available at:

infrastructure/jenkins/pipelines/agent-validation.Jenkinsfile

### Validation Results

- Controller-agent communication verified
- Docker daemon connectivity verified
- CI/CD tools verified
- Workspace allocation verified
- Shell command execution verified
- Workspace file creation verified

## GitHub Integration

The application pipeline is configured using Pipeline script from SCM.

- Job name: jenkins-cicd-project
- SCM: Git
- Repository: https://github.com/ines-jbr/jenkins-cicd-project.git
- Branch: main
- Credentials: None (public repository)
- Script path: Jenkinsfile
- Lightweight checkout: Enabled

GitHub connectivity was successfully validated from both
the Jenkins controller and the agent.

The default source code checkout is disabled to allow
explicit checkout management within the pipeline.

## Automated Quality Gates and Reporting

The CI pipeline implements automated code quality checks
and unit testing.

### Quality Gates

- Ruff linting
- Ruff formatting validation
- Pytest unit tests
- Minimum code coverage: 90%

### Reporting

- JUnit XML: reports/junit.xml
- Coverage XML: reports/coverage.xml
- Reports published through Jenkins plugins
- XML reports archived as build artifacts

### Validation

- Successful pipeline execution
- Linting failure detection
- Unit test failure detection
- Coverage threshold enforcement
- Report publishing during test failures
- Pipeline recovery after corrections

## Container Security Scanning

Trivy automatically scans every Docker image built by Jenkins.

### Security Policy

- Scan operating system and application dependencies.
- Block fixable HIGH and CRITICAL vulnerabilities.
- Report unfixed vulnerabilities for further review.
- Archive complete vulnerability reports as build artifacts.

## Docker Hub Authentication and Image Publishing

### Authentication

- Personal access token with Read and Write permissions.
- Jenkins credential type: Username with password.
- Credential ID: dockerhub-credentials.
- Secure authentication using --password-stdin.
- Temporary Docker configuration and automatic cleanup.
- No credentials stored in the Git repository.

### Image Tagging Strategy

Images are tagged using the Jenkins build number and
the Git commit short SHA.

Format: build-<BUILD_NUMBER>-<GIT_SHORT_SHA>

Example: build-35-a3f9c12

Repository: inesjbr/jenkins-cicd-app

### Publishing Policy

Images are published only after passing:

- Ruff linting and formatting checks.
- Pytest unit tests.
- Minimum code coverage of 90%.
- Docker image build.
- Trivy security gate.

### Validation

- Successful Docker Hub authentication.
- Automatic image tagging.
- Successful image publishing.
- Publishing blocked when the security stage fails.
- Pipeline recovery after failure.

## Automatic Pipeline Triggers

The Jenkins pipeline uses SCM polling to automatically
detect changes in the GitHub repository.

### Configuration

- Trigger: pollSCM('* * * * *')
- Polling interval: One minute
- Monitored branch: main
- Trigger configuration managed through Jenkinsfile

### Validation

- Automatic detection of new Git commits.
- Pipeline execution without manual intervention.
- Automatic Docker image tagging and publishing.

### Architecture Decision

SCM polling is used because the Jenkins controller runs
locally and is not directly accessible from GitHub.

GitHub webhooks are an alternative for environments
where Jenkins has a secure, reachable webhook endpoint.