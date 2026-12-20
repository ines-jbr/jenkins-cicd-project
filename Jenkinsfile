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
                echo 'Running automated unit tests and measuring coverage'

                sh '''
                    rm -rf reports
                    mkdir -p reports

                    .venv/bin/python -m pytest -v \
                        --junitxml=reports/junit.xml \
                        --cov=app \
                        --cov-report=term-missing \
                        --cov-report=xml:reports/coverage.xml \
                        --cov-fail-under=100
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