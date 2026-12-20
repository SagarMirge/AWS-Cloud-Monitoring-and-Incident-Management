# AWS Cloud Monitoring & Incident Management

A small learning project demonstrating cloud operations, Linux monitoring, log analysis,
infrastructure as code, and CI/CD fundamentals.

## Architecture

- **AWS EC2**: Linux host for a sample application.
- **Amazon CloudWatch**: infrastructure metrics and alarms.
- **Bash**: local CPU, memory, disk, and service health checks.
- **Python**: summarize application log errors.
- **Terraform**: example EC2 and CloudWatch alarm configuration.
- **Jenkins**: illustrative pipeline for validation and deployment steps.
- **Docker**: optional containerized sample app.

## Repository layout

```text
.
├── scripts/
│   ├── health_check.sh
│   └── analyze_logs.py
├── app/
│   ├── app.py
│   └── requirements.txt
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── Dockerfile
├── Jenkinsfile
└── sample-logs/
    └── app.log
```

## Run the local monitoring scripts

Linux/macOS:

```bash
chmod +x scripts/health_check.sh
./scripts/health_check.sh
python3 scripts/analyze_logs.py sample-logs/app.log
```

The health-check script prints CPU load, memory, disk usage, and a timestamp.
The log analyzer counts ERROR and WARNING entries in the supplied sample log.

## Run the sample application

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements.txt
python app/app.py
```

Open `http://127.0.0.1:5000/health` locally. This sample endpoint is for demonstration,
not a production health or security check.

## Build the Docker image

```bash
docker build -t cloud-ops-demo .
docker run --rm -p 5000:5000 cloud-ops-demo
```

## Terraform (optional AWS exercise)

1. Install Terraform and configure AWS credentials using an approved local profile or role.
2. Copy `terraform/terraform.tfvars.example` to `terraform/terraform.tfvars`.
3. Set an existing subnet ID, security group ID, and a valid AMI ID for your region.
4. Review the plan carefully before applying:

```bash
cd terraform
terraform init
terraform fmt -check
terraform validate
terraform plan
```

Only run `terraform apply` if you understand the resources and possible charges.
