pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Python syntax check') {
            steps {
                sh 'python3 -m py_compile app/app.py scripts/analyze_logs.py'
            }
        }

        stage('Shell syntax check') {
            steps {
                sh 'bash -n scripts/health_check.sh'
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t cloud-ops-demo:${BUILD_NUMBER} .'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Demo placeholder: configure an approved deployment target and credentials.'
            }
        }
    }
}
