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