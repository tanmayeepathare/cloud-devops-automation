
pipeline {
    agent any

    stages {
        stage('Build Information') {
            steps {
                echo 'Repository downloaded successfully!'
                echo 'Cloud Operations Dashboard'
                echo 'Jenkins pipeline is working!'
            }
        }

        stage('Automated Testing') {
            steps {
                sh 'python3 -m pip install --break-system-packages -r requirements.txt'
                sh 'python3 -m pytest'
            }
        }
    }
}
