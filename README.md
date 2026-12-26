# Cloud Operations Dashboard – End-to-End Cloud DevOps Automation

## Project Overview

Cloud Operations Dashboard is an end-to-end Cloud DevOps project that automates application testing, Docker image building, configuration management, deployment to AWS EC2, and application monitoring.

The project demonstrates how DevOps tools and AWS services work together in a deployment workflow.

## Technology Stack

- **Programming:** Python, Flask
- **Version Control:** Git, GitHub
- **CI/CD:** Jenkins
- **Containerization:** Docker
- **Configuration Management:** Ansible
- **Infrastructure as Code:** Terraform
- **Cloud Platform:** AWS
- **Monitoring:** Prometheus, Grafana
- **AWS Services:** EC2, S3, RDS, IAM, VPC, CloudWatch

## Project Architecture

1. Application development using Flask.
2. Source code management through Git and GitHub.
3. Jenkins pipeline execution.
4. Automated Python testing using pytest.
5. Docker image creation.
6. Ansible configuration management.
7. Application deployment to AWS EC2.
8. Deployment health verification.
9. Prometheus metrics collection.
10. Grafana monitoring dashboards.

## Application Features

- Flask-based Cloud Operations Dashboard.
- Application health endpoint.
- JSON status API.
- Prometheus application metrics.
- AWS S3 integration for log storage.
- AWS RDS database integration.
- CloudWatch logging and monitoring.

## Important Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Dashboard homepage |
| `/health` | Application health |
| `/api/status` | Application status in JSON |
| `/metrics` | Prometheus metrics |
| `/api/db-health` | Database health |
| `/api/upload-log` | Log upload functionality |

## CI/CD Pipeline

The Jenkins pipeline automates:

- Build information
- Windows build agent verification
- Automated testing
- Docker image building
- Ansible configuration management
- AWS EC2 deployment
- Deployment health checks

**Verified result:** Jenkins pipeline completed successfully, with all stages passing and four automated tests passing.

## AWS Deployment

The application is deployed on an AWS EC2 Ubuntu instance using Docker.

The deployment uses an IAM role for AWS service access rather than storing AWS access keys on the EC2 instance.

Integrated services include:

- Amazon S3
- Amazon RDS
- Amazon CloudWatch
- Amazon EC2
- AWS IAM and VPC

## Monitoring

Prometheus collects Flask application metrics through the `/metrics` endpoint.

Grafana provides dashboards containing:

1. HTTP Requests
2. Total HTTP Requests
3. HTTP Request Rate
4. Average Response Time
5. HTTP Error Requests

The EC2 application's metrics are collected through a secure SSH tunnel to the local Prometheus installation.

## Project Outcome

The project demonstrates an integrated Cloud DevOps workflow involving source control, automated testing, containerization, configuration management, AWS deployment, and application monitoring.

The Jenkins deployment pipeline and EC2 application health check have been successfully verified.

## Future Improvements

- Domain name and DNS configuration
- HTTPS and SSL
- Gunicorn production server
- Nginx reverse proxy
- API authentication and access control
- Improved production monitoring

## Author

Tanmayee B. Pathare

Information Technology – Cloud DevOps Project