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