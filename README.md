# Cloud Operations Dashboard – End-to-End Cloud DevOps Automation

## Project Overview

Cloud Operations Dashboard is an end-to-end Cloud DevOps project that automates application testing, Docker image building, configuration management, deployment to AWS EC2, and production application monitoring.

The project demonstrates how DevOps tools, cloud infrastructure, CI/CD automation, security practices, and monitoring services work together in a deployment workflow.

## Technology Stack

- **Programming:** Python, Flask
- **Version Control:** Git, GitHub
- **CI/CD:** Jenkins
- **Containerization:** Docker
- **Configuration Management:** Ansible
- **Infrastructure as Code:** Terraform
- **Cloud Platform:** AWS
- **Web Server:** Nginx
- **Application Server:** Gunicorn
- **Monitoring:** Prometheus, Grafana
- **Security:** API Key Authentication, HTTPS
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
9. Gunicorn application server configuration.
10. Nginx reverse proxy and HTTPS configuration.
11. API key authentication for protected endpoints.
12. Prometheus metrics collection.
13. Grafana monitoring dashboards and alert rules.

## Application Features

- Flask-based Cloud Operations Dashboard.
- Application health endpoint.
- JSON status API.
- Prometheus application metrics.
- AWS S3 integration for log storage.
- AWS RDS MySQL database integration.
- CloudWatch logging and monitoring.
- API key authentication for the S3 upload endpoint.
- Production deployment using Gunicorn and Nginx.
- HTTPS enabled with Let's Encrypt SSL certificate.

## Important Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Dashboard homepage |
| `/health` | Application health |
| `/api/status` | Application status in JSON |
| `/metrics` | Prometheus metrics |
| `/api/db-health` | Database health |
| `/api/upload-log` | Authenticated log upload functionality |

## CI/CD Pipeline

The Jenkins pipeline automates:

- Build information
- Windows build agent verification
- Automated testing
- Docker image building
- Ansible configuration management
- AWS EC2 deployment
- Deployment health checks

**Verified result:** Jenkins pipeline completed successfully, with all deployment stages passing and seven automated tests passing.

## AWS Deployment

The application is deployed on an AWS EC2 Ubuntu instance using Docker.

The production application uses Gunicorn behind an Nginx reverse proxy and is accessible through HTTPS.

The deployment uses an IAM role for AWS service access rather than storing AWS access keys on the EC2 instance.

Integrated services include:

- Amazon S3
- Amazon RDS
- Amazon CloudWatch
- Amazon EC2
- AWS IAM and VPC

## Security

- API key authentication for the S3 log upload endpoint.
- Secure API key comparison using `hmac.compare_digest`.
- Environment variables for application secrets.
- HTTPS enabled using Let's Encrypt.
- Nginx reverse proxy configuration.
- Restricted SSH access through AWS security group rules.
- Secure Prometheus metrics access through an SSH tunnel.

## Monitoring

Prometheus collects Flask application metrics through the `/metrics` endpoint.

Grafana provides dashboards containing:

1. HTTP Requests
2. Total HTTP Requests
3. HTTP Request Rate
4. Average Response Time
5. HTTP Error Requests

The EC2 application's metrics are collected through a secure SSH tunnel to the local Prometheus installation.

### Grafana Alert Rules

Three production monitoring alert rules have been configured:

1. **Application Down:** Detects when the Prometheus production target becomes unavailable.
2. **High HTTP Errors:** Detects when the HTTP error rate exceeds 5%.
3. **High Response Time:** Detects when average application response time exceeds one second.

Alerts are evaluated every minute.

**Note:** Grafana email notifications require SMTP configuration, which has not yet been completed.

## Project Outcome

The project demonstrates an integrated Cloud DevOps workflow involving source control, automated testing, containerization, infrastructure provisioning, configuration management, AWS deployment, application security, HTTPS configuration, and production monitoring.

The Jenkins deployment pipeline, EC2 application health check, API authentication, Prometheus metrics collection, Grafana dashboards, and alert rules have been successfully verified.

## Future Improvements

- Configure SMTP for Grafana email notifications.
- Move Prometheus and Grafana to an always-on monitoring environment.
- Implement advanced monitoring and notification policies.
- Improve alerting and application observability.
- Implement automated backup and recovery procedures.

## Author

Tanmayee B. Pathare

Information Technology – Cloud DevOps Project

GitHub: https://github.com/tanmayeepathare

Project Repository: https://github.com/tanmayeepathare/cloud-devops-automation
