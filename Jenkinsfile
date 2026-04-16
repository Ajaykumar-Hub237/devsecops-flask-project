pipeline {
    agent any

    environment {
        // Nee Docker Hub username tho replace cheyi
        DOCKER_IMAGE = "ajaykumarhub237/devsecops-flask-project"
        IMAGE_TAG = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Unit Tests & SAST') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt pytest bandit safety
                    
                    # 1. Run Unit Tests
                    export PYTHONPATH=$PYTHONPATH:.
                    pytest tests/test_app.py
                    
                    # 2. SAST Scan (Bandit)
                    # || true peduthunnam endukante vulnerabilities unna build fail avvakunda report chudali ani
                    bandit -r ./src -f txt > bandit_results.txt || true
                '''
            }
        }

        stage('SCA Scan (Safety)') {
            steps {
                sh '''
                    . venv/bin/activate
                    safety check -r requirements.txt --full-report || true
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh "docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} ."
                sh "docker tag ${DOCKER_IMAGE}:${IMAGE_TAG} ${DOCKER_IMAGE}:latest"
            }
        }

        stage('Container Vulnerability Scan (Trivy)') {
            steps {
                // Image lo unna Critical problems ni scan chestundi
                sh "trivy image --severity HIGH,CRITICAL ${DOCKER_IMAGE}:${IMAGE_TAG}"
            }
        }

        stage('K8s Deployment') {
            steps {
                // Manifest file ni apply chestunnam
                // Mundu minikube start ayyi undali nee VM lo
                sh "kubectl apply -f k8s/deployment.yaml"
                
                echo "Deployment Successful! Check your app using: kubectl get pods"
            }
        }
    }

    post {
        always {
            // Build ayyaka files ni archive chestundi
            archiveArtifacts artifacts: 'bandit_results.txt', fingerprint: true
            echo "Pipeline finished. Please check the scan reports."
        }
        success {
            echo "Great Job Ajay! Everything passed successfully."
        }
        failure {
            echo "Pipeline failed. Check the logs to fix security or code issues."
        }
    }
}