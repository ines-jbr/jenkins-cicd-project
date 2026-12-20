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
                    echo "Execution user:"
                    whoami

                    echo "Agent hostname:"
                    hostname

                    echo "Workspace:"
                    pwd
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