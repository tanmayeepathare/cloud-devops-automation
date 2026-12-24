
# VPC Outputs
output "vpc_id" {
  description = "ID of the CloudOps VPC"
  value       = aws_vpc.cloudops_vpc.id
}

output "vpc_cidr" {
  description = "CIDR block of the CloudOps VPC"
  value       = aws_vpc.cloudops_vpc.cidr_block
}

# Subnet Outputs
output "public_subnet_id" {
  description = "ID of the CloudOps public subnet"
  value       = aws_subnet.public_subnet.id
}

output "private_subnet_id" {
  description = "ID of the CloudOps private subnet"
  value       = aws_subnet.private_subnet.id
}

# Security Group Output
output "security_group_id" {
  description = "ID of the CloudOps web security group"
  value       = aws_security_group.web_sg.id
}

# Internet Gateway Output
output "internet_gateway_id" {
  description = "ID of the CloudOps Internet Gateway"
  value       = aws_internet_gateway.igw.id
}

# Route Table Outputs
output "public_route_table_id" {
  description = "ID of the CloudOps public route table"
  value       = aws_route_table.public_rt.id
}

output "private_route_table_id" {
  description = "ID of the CloudOps private route table"
  value       = aws_route_table.private_rt.id
}

# Availability Zone Output
output "availability_zone" {
  description = "Availability zone used by CloudOps subnets"
  value       = data.aws_availability_zones.available.names[0]
}
