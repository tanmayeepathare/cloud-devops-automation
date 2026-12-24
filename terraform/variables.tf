
# AWS Region
variable "aws_region" {
  description = "AWS region for CloudOps infrastructure"
  type        = string
  default     = "ap-south-1"
}

# Project Name
variable "project_name" {
  description = "Name of the CloudOps project"
  type        = string
  default     = "cloudops"
}

# Environment
variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "development"
}

# VPC CIDR
variable "vpc_cidr" {
  description = "CIDR block for CloudOps VPC"
  type        = string
  default     = "10.0.0.0/16"
}

# Public Subnet CIDR
variable "public_subnet_cidr" {
  description = "CIDR block for the CloudOps public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

# Private Subnet CIDR
variable "private_subnet_cidr" {
  description = "CIDR block for the CloudOps private subnet"
  type        = string
  default     = "10.0.2.0/24"
}

# Web Application Port
variable "web_port" {
  description = "HTTP port for the CloudOps web application"
  type        = number
  default     = 80
}
