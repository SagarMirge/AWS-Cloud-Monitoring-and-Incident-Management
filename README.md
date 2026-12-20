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

> Learning/demo project. Review costs, security, IAM permissions, and regional availability
> before deploying anything in AWS. The Terraform example intentionally uses an existing
> security group and subnet; it does not open inbound ports or create public access.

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
Destroy resources you created when finished: `terraform destroy`.

The EC2 example uses an existing security group. Ensure that it follows least-privilege
rules and does not expose SSH or application ports to the whole internet.

## Jenkins

The `Jenkinsfile` demonstrates a basic pipeline: checkout, syntax checks, Docker build,
and a placeholder deployment stage. Configure credentials and a real deployment target
inside Jenkins before enabling deployment. Never commit secrets, access keys, or tokens.

## CloudWatch

The Terraform example creates a CPU utilization alarm for the EC2 instance.
For a real environment, add operational dashboards, log collection, notification routing,
and documented incident response procedures appropriate to your organization.

## Suggested interview explanation

"I built a learning project to practice cloud operations. It checks Linux host health,
analyzes application logs, demonstrates CloudWatch alerting for EC2 CPU utilization,
and uses Terraform and Jenkins to illustrate repeatable infrastructure and delivery
workflows. I used the sample logs to practice identifying and documenting issues."

## Important

Do not describe this as production experience or claim an uptime/SLA result unless you
have actually measured it in a real environment. Update this README with screenshots,
test results, and the exact steps you personally completed.
