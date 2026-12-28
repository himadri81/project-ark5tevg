pipeline {
    agent any
    environment {
        IMAGE_NAME = 'himadri81/project-ark5tevg'
    }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url:'https://github.com/himadri81/project-ark5tevg'
            }
        }
        stage('Build Docker image') {
            steps {
                bat "docker build -t %IMAGE_NAME%:latest ."
            }
        }
        stage('Push to Dockerhub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'docker', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    bat """
                    echo %DOCKER_PASS% |
                    docker login -u %DOCKER_USER% --password-stdin
                    docker push %IMAGE_NAME%:latest
                    docker logout
                    """
                }
            }
        }
    }
}
