variable "aws_region" {
  description = "AWS region for the demo resources"
  type        = string
  default     = "ap-south-1"
}

variable "ami_id" {
  description = "A valid Linux AMI ID for the selected region"
  type        = string
}

variable "subnet_id" {
  description = "ID of an existing subnet"
  type        = string
}

variable "security_group_id" {
  description = "ID of an existing, reviewed security group"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}
