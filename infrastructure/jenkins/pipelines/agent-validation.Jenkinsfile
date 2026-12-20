pipeline {
    agent {
        label 'cicd'
    }

    stages {

        stage('Environment Validation') {
            steps {
                sh '''
                    echo "=== Execution Environment ==="
                    whoami
                    hostname
                    pwd
                    id
                '''
            }
        }

        stage('Tools Validation') {
            steps {
                sh '''
                    echo "=== Java ==="
                    java -version

                    echo "=== Git ==="
                    git --version

                    echo "=== Python ==="
                    python --version

                    echo "=== Docker ==="
                    docker --version

                    echo "=== Trivy ==="
                    trivy --version

                    echo "=== Kubernetes ==="
                    kubectl version --client
                '''
            }
        }

        stage('Docker Daemon Validation') {
            steps {
                sh '''
                    docker version
                    docker ps
                '''
            }
        }

        stage('Workspace Validation') {
            steps {
                sh '''
                    echo "Jenkins agent validation successful" > validation.txt
                    cat validation.txt
                    ls -la
                '''
            }
        }
    }

    post {
        success {
            echo 'Agent validation completed successfully!'
        }

        failure {
            echo 'Agent validation failed!'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}