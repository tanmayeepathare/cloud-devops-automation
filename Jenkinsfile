
pipeline {
    agent { label 'windows-docker' }

    stages {
        stage('Build Information') {
            steps {
                echo 'Cloud Operations Dashboard'
                echo 'Jenkins CI/CD Pipeline'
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
                bat 'docker build -t cloud-operations-dashboard:latest .'
            }
        }

        stage('Ansible Configuration Management') {
            steps {
                bat 'wsl -d Ubuntu -- ansible-playbook /mnt/c/Users/Administrator/OneDrive/Desktop/cloud-devops-automation/ansible/setup.yml'
            }
        }

        stage('Deploy to AWS EC2') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deploy-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    bat '''
                    icacls "%SSH_KEY%" /inheritance:r
                    icacls "%SSH_KEY%" /grant:r "%USERNAME%:R"
                    ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=accept-new %SSH_USER%@13.201.84.232 "set -e; cd ~/cloud-devops-automation; git pull origin main; docker build -t cloud-operations-dashboard:latest .; docker rm -f cloud-dashboard || true; docker run -d --name cloud-dashboard --restart unless-stopped --network host --env-file .env cloud-operations-dashboard:latest"
                    '''
                }
            }
        }

        stage('Deployment Health Check') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deploy-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    bat '''
                    icacls "%SSH_KEY%" /inheritance:r
                    icacls "%SSH_KEY%" /grant:r "%USERNAME%:F"
                    ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=accept-new %SSH_USER%@13.201.84.232 "sleep 5; curl -fsS http://127.0.0.1:5000/health"
                    '''
                }
            }
        }
    }
}
