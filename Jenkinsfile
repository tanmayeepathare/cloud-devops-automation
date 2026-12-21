
pipeline {
    agent { label 'windows-docker' }

    stages {
        stage('Build Information') {
            steps {
                echo 'Repository downloaded successfully!'
                echo 'Cloud Operations Dashboard'
                echo 'Jenkins pipeline is working!'
            }
        }

        stage('Check Windows Agent') {
            steps {
                bat 'java -version'
                bat 'py --version'
                bat 'docker --version'
            }
        }

        stage('Automated Testing') {
            steps {
                bat 'py -m pip install -r requirements.txt'
                bat 'py -m pytest'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t cloud-operations-dashboard .'
            }
        }
    }
}
