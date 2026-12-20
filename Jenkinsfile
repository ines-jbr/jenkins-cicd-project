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