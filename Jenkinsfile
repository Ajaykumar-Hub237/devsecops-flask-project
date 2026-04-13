pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        
        stage('SAST - Bandit Scan') {
            steps {
                sh 'pip install bandit'
                sh 'bandit -r ./src -f txt > bandit_results.txt || true'
            }
        }
        
        stage('SCA - Safety Scan') {
            steps {
                sh 'pip install safety'
                sh 'safety check -r requirements.txt || true'
            }
        }

        stage('Build & Container Scan') {
            steps {
                sh 'docker build -t devsecops-app:latest .'
                // Trivy tool installation required on Jenkins
                sh 'trivy image --severity HIGH,CRITICAL devsecops-app:latest'
            }
        }
    }
}