output "instance_id" {
  description = "ID of the demo EC2 instance"
  value       = aws_instance.monitoring_demo.id
}

output "instance_type" {
  value = aws_instance.monitoring_demo.instance_type
}
