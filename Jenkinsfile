
pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        timeout(time: 10, unit: 'MINUTES')
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t telecom-ticket:ci-${BUILD_NUMBER} .'
            }
        }

        stage('Deploy Test Container') {
            steps {
                sh 'docker run -d --name telecom-ci-${BUILD_NUMBER} -p 127.0.0.1:5001:5000 telecom-ticket:ci-${BUILD_NUMBER}'
            }
        }

        stage('Smoke Testing') {
            steps {
                sh '''
                    curl -fsS --retry 10 --retry-connrefused \
                        --retry-delay 2 http://127.0.0.1:5001/health

                    bash scripts/smoke-test.sh http://127.0.0.1:5001
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f telecom-ci-${BUILD_NUMBER} || true'
            sh 'docker image rm telecom-ticket:ci-${BUILD_NUMBER} || true'
        }

        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Investigate console logs.'
        }
    }
}

