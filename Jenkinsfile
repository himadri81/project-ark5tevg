pipeline {
    agent any
    environment {
        IMAGE_NAME = 'himadri25/project-ark5tevg'
    }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url:'https://github.com/himadri81/project-ark5tevg'
            }
        }
        stage('Build Docker image') {
            steps {
                sh "docker build -t ${IMAGE_NAME}:latest ."
            }
        }
        stage('Push to DockerHub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: '3d5c6cb5-cdb9-41e4-b5d2-1aa4785df91a',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        set +x
        
                        echo "$DOCKER_PASS" | docker login \
                            -u "$DOCKER_USER" \
                            --password-stdin
        
                        docker push "$IMAGE_NAME:latest"
        
                        docker logout
                    '''
                }
            }
        }
    }
}
