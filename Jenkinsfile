
pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    environment {
        IMAGE_NAME = 'student-grade-manager'
        CONTAINER_NAME = 'grade-manager'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt pytest
                    pytest -v
                '''
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t student-grade-manager .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f grade-manager || true
                    docker run -d --name grade-manager \
                        -p 5000:5000 student-grade-manager
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    sleep 5
                    curl --fail http://127.0.0.1:5000/api/students
                '''
            }
        }
    }

    post {
        success {
            echo 'Student Grade Manager deployed successfully!'
        }
        failure {
            echo 'Student Grade Manager pipeline failed!'
        }
    }
}
