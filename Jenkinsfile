pipeline {
    agent {
        label 'cicd'
    }

    options {
        skipDefaultCheckout(true)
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

                sh '''
                    echo "=== Repository Content ==="
                    ls -la

                    echo "=== Current Commit ==="
                    git log -1 --oneline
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
                echo 'Running automated unit tests'

                sh '''
                    echo "=== Pytest Unit Tests ==="
                    .venv/bin/python -m pytest -v
                '''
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