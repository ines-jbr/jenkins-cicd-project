pipeline {
    agent {
        label 'cicd'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('* * * * *')
    }

    environment {
        IMAGE_NAME = 'inesjbr/jenkins-cicd-app'
    }

    stages {
        stage('Initialize') {
            steps {
                echo 'Starting CI/CD pipeline'

                sh '''
                    whoami
                    hostname
                    pwd
                '''
            }
        }

        stage('Checkout') {
            steps {
                echo 'Retrieving source code from GitHub'

                checkout scm

                script {
                    env.GIT_SHORT_SHA = sh(
                        script: 'git rev-parse --short=7 HEAD',
                        returnStdout: true
                    ).trim()

                    env.IMAGE_TAG = "build-${env.BUILD_NUMBER}-${env.GIT_SHORT_SHA}"
                }

                sh '''
                    echo "=== Repository Content ==="
                    ls -la

                    echo "=== Current Commit ==="
                    git log -1 --oneline

                    echo "=== Image Information ==="
                    echo "Build Number: ${BUILD_NUMBER}"
                    echo "Git Commit: ${GIT_SHORT_SHA}"
                    echo "Image Tag: ${IMAGE_TAG}"
                    echo "Full Image Name: ${IMAGE_NAME}:${IMAGE_TAG}"
                '''
            }
        }
        stage('Install Dependencies') {
            steps {
                echo 'Installing application dependencies'

                sh '''
                    echo "=== Python Version ==="
                    python --version

                    echo "=== UV Version ==="
                    uv --version

                    echo "=== Create Virtual Environment ==="
                    uv venv --clear --python 3.14 .venv

                    echo "=== Install Dependencies ==="
                    uv pip install --python .venv/bin/python -r requirements-dev.txt

                    echo "=== Installed Packages ==="
                    uv pip list --python .venv/bin/python
                '''
            }
        }
        stage('Code Quality') {
            steps {
                echo 'Checking source code quality'

                sh '''
                    echo "=== Ruff Linting ==="
                    .venv/bin/ruff check .

                    echo "=== Ruff Formatting ==="
                    .venv/bin/ruff format --check .
                '''
            }
        }
        stage('Unit Tests') {
            steps {
                echo 'Running automated unit tests and measuring coverage'

                sh '''
                    rm -rf reports
                    mkdir -p reports

                    .venv/bin/python -m pytest -v \
                        --junitxml=reports/junit.xml \
                        --cov=app \
                        --cov-report=term-missing \
                        --cov-report=xml:reports/coverage.xml \
                        --cov-fail-under=90
                '''
            }
            post {
                always {
                    junit 'reports/junit.xml'

                    recordCoverage(
                        tools: [
                            [
                                parser: 'COBERTURA',
                                pattern: 'reports/coverage.xml'
                            ]
                        ]
                    )

                    archiveArtifacts(
                        artifacts: 'reports/*.xml',
                        fingerprint: true
                    )
                }
            }
        }
        stage('Docker Build') {
            steps {
                echo 'Building application Docker image'

                sh '''
                    echo "=== Building Docker Image ==="

                    docker build \
                        -t "${IMAGE_NAME}:${IMAGE_TAG}" \
                        .

                    echo "=== Image Information ==="

                    docker image inspect "${IMAGE_NAME}:${IMAGE_TAG}" \
                        --format 'Image ID: {{.Id}} | Size: {{.Size}} bytes'

                    docker images "${IMAGE_NAME}:${IMAGE_TAG}"
                '''
            }
        }
        stage('Security Scan') {
            steps {
                echo 'Scanning Docker image with Trivy'

                sh '''
                    mkdir -p reports
                    rm -f reports/trivy.json

                    echo "=== Generate Complete Security Report ==="

                    trivy image \
                        --image-src docker \
                        --scanners vuln \
                        --format json \
                        --output reports/trivy.json \
                        --exit-code 0 \
                        "${IMAGE_NAME}:${IMAGE_TAG}"

                    echo "=== Enforce Security Quality Gate ==="

                    trivy image \
                        --image-src docker \
                        --scanners vuln \
                        --severity HIGH,CRITICAL \
                        --ignore-unfixed \
                        --exit-code 1 \
                        "${IMAGE_NAME}:${IMAGE_TAG}"
                '''
            }
            post {
                always {
                    archiveArtifacts(
                        artifacts: 'reports/trivy.json',
                        fingerprint: true,
                        allowEmptyArchive: true
                    )
                }
            }
        }
        stage('Docker Hub Authentication') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKERHUB_USERNAME',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        echo "=== Docker Hub Authentication ==="

                        printf '%s' "$DOCKERHUB_TOKEN" | docker login \
                            --username "$DOCKERHUB_USERNAME" \
                            --password-stdin

                        echo "Authentication successful"

                        docker logout
                    '''
                }
            }
        }
        stage('Publish Image') {
            steps {
                echo 'Publishing validated Docker image to Docker Hub'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKERHUB_USERNAME',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        echo "=== Docker Hub Authentication ==="

                        printf '%s' "$DOCKERHUB_TOKEN" | docker login \
                            --username "$DOCKERHUB_USERNAME" \
                            --password-stdin

                        echo "=== Publishing Docker Image ==="

                        docker push "${IMAGE_NAME}:${IMAGE_TAG}"

                        echo "=== Image Published Successfully ==="

                        echo "Image: ${IMAGE_NAME}:${IMAGE_TAG}"

                        docker logout
                    '''
                }
            }
        }
        stage('Deploy to Kubernetes') {
            steps {
                echo 'Deploying application to Kubernetes'

                withCredentials([
                    file(
                        credentialsId: 'kubernetes-credentials',
                        variable: 'KUBECONFIG'
                    )
                ]) {
                   sh '''
                        set -e

                        echo "=== Save Previous Revision ==="

                        rm -f previous-revision.txt

                        if kubectl get deployment flask-app \
                            -n jenkins-cicd --ignore-not-found -o name | grep -q .; then

                            kubectl rollout status deployment/flask-app \
                                -n jenkins-cicd --timeout=120s

                            kubectl get deployment flask-app \
                                -n jenkins-cicd \
                                -o jsonpath='{.metadata.annotations.deployment\\.kubernetes\\.io/revision}' \
                                > previous-revision.txt

                            echo "Previous revision: $(cat previous-revision.txt)"
                        else
                            echo "First deployment: no previous revision available"
                        fi

                        echo "=== Application Image ==="
                        echo "${IMAGE_NAME}:${IMAGE_TAG}"

                        echo "=== Prepare Deployment ==="
                        kubectl set image \
                            -f k8s/deployment.yaml \
                            flask="${IMAGE_NAME}:nonexistent-test-version" \
                            --local \
                            -o yaml > deployment-rendered.yaml

                        echo "=== Apply Deployment ==="
                        kubectl apply -f deployment-rendered.yaml

                        echo "=== Apply Service ==="
                        kubectl apply -f k8s/service.yaml

                        echo "=== Kubernetes Resources ==="
                        kubectl get deployments,services,pods \
                            -n jenkins-cicd

                        rm -f deployment-rendered.yaml
                    '''
                }
            }
        }
        stage('Verify Rollout') {
            steps {
                withCredentials([
                    file(
                        credentialsId: 'kubernetes-credentials',
                        variable: 'KUBECONFIG'
                    )
                ]) {
                    sh '''
                        set -e

                        echo "=== Verify Deployment Rollout ==="

                        if kubectl rollout status deployment/flask-app \
                            -n jenkins-cicd --timeout=120s; then

                            echo "Deployment successful"

                        else
                            echo "Deployment verification failed"

                            if [ -s previous-revision.txt ]; then

                                PREVIOUS_REVISION=$(cat previous-revision.txt)

                                echo "Rolling back to revision ${PREVIOUS_REVISION}"

                                kubectl rollout undo deployment/flask-app \
                                    -n jenkins-cicd \
                                    --to-revision="${PREVIOUS_REVISION}"

                                kubectl rollout status deployment/flask-app \
                                    -n jenkins-cicd --timeout=120s

                                echo "Rollback successful"

                            else
                                echo "No previous working revision available"
                            fi

                            exit 1
                        fi

                        kubectl get deployments,pods -n jenkins-cicd
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully.'
        }

        failure {
            echo 'Pipeline failed.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}