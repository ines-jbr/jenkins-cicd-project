FROM docker:cli AS docker-cli
FROM aquasec/trivy:latest AS trivy
FROM ghcr.io/astral-sh/uv:latest AS uv

FROM jenkins/inbound-agent:jdk21

USER root

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        git \
        curl \
        ca-certificates \
        unzip \
        jq && \
    rm -rf /var/lib/apt/lists/*

# Install Docker CLI and Buildx
COPY --from=docker-cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker-cli /usr/local/libexec/docker/cli-plugins/ \
    /usr/local/libexec/docker/cli-plugins/

# Install Trivy
COPY --from=trivy /usr/local/bin/trivy /usr/local/bin/trivy

# Install uv for Python management
COPY --from=uv /uv /usr/local/bin/uv

# Install kubectl
ARG KUBECTL_VERSION=v1.37.0
ARG TARGETARCH

RUN curl -fsSL \
    "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/${TARGETARCH}/kubectl" \
    -o /usr/local/bin/kubectl && \
    chmod +x /usr/local/bin/kubectl

# Return to the non-root Jenkins user
USER jenkins

# Install Python 3.14
ENV PATH="/home/jenkins/.local/bin:${PATH}"

RUN uv python install 3.14 --default

WORKDIR /home/jenkins/agent