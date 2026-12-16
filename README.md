# Enterprise DevSecOps CI/CD on Azure

A portfolio-ready reference project demonstrating Python, Docker, Terraform, Azure Container Registry, AKS, Azure DevOps multi-stage pipelines, security scanning and Kubernetes deployment.

## Architecture

GitHub push → Azure Pipelines → unit tests → Checkov + Gitleaks → Docker build → Trivy scan → ACR push → AKS deployment → rollout verification.

## Repository layout

- `app/` – Flask application, tests and Dockerfile
- `terraform/` – Azure Resource Group, ACR, AKS and AcrPull role assignment
- `kubernetes/` – Kubernetes Deployment and LoadBalancer Service
- `azure-pipelines.yml` – CI/CD pipeline

## 1. Run locally

```bash
cd app
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt pytest
pytest -q
docker build -t devsecops-demo:local .
docker run --rm -p 5000:5000 devsecops-demo:local
```

Open `http://localhost:5000`, `http://localhost:5000/health` and `http://localhost:5000/metrics`.

## 2. Provision Azure infrastructure

Prerequisites: Azure CLI, Terraform >= 1.6, an Azure subscription and permission to create resources and role assignments.

```bash
az login
az account set --subscription "<SUBSCRIPTION_ID>"
cd terraform
terraform init
$env:TF_VAR_subscription_id="<SUBSCRIPTION_ID>"   # PowerShell
terraform plan
terraform apply
```

Use a remote Azure Storage backend for team/production use; this demo intentionally keeps backend configuration separate. Review region and VM SKU availability before applying.

## 3. Configure Azure DevOps

1. Push this repository to GitHub or Azure Repos.
2. Create an Azure DevOps pipeline from `azure-pipelines.yml`.
3. Create an Azure Resource Manager service connection using workload identity federation where possible.
4. Create an ACR Docker Registry service connection named to match `ACR_SERVICE_CONNECTION`.
5. Add pipeline variables: `ACR_SERVICE_CONNECTION`, `ACR_LOGIN_SERVER`, `AKS_RESOURCE_GROUP`, `AKS_CLUSTER_NAME`, and `AZURE_SERVICE_CONNECTION`.
6. Ensure the service connection can push to ACR and access AKS. Ensure the AKS identity has `AcrPull`.
7. Run the pipeline and inspect each stage.

## 4. Verify deployment

```bash
az aks get-credentials --resource-group "<RESOURCE_GROUP>" --name "<AKS_NAME>"
kubectl get pods
kubectl get svc devsecops-demo
kubectl rollout status deployment/devsecops-demo
```

Open the external IP shown by the LoadBalancer service.

## 5. Cleanup to avoid Azure charges

```bash
cd terraform
terraform destroy
```

Delete only the resource group created for this demo, after verifying it contains no other resources.

## Important implementation notes

- The pipeline is a practical starter template, not a turnkey production release. Configure the service connection names and variables to match your Azure DevOps project.
- Add SonarQube using your organization's SonarQube service connection/task if you want code-quality gates.
- For production, use remote state with locking, private networking, managed identities, image signing, policy enforcement, approvals, and a dedicated monitoring stack.
- `LoadBalancer` creates a billable Azure load balancer/public IP. Destroy resources after the demo.
- Pin container scanner images and dependencies to approved versions in a production pipeline.
- Terraform creates AKS and ACR; the pipeline deploys the application. The Terraform run is a separate bootstrap step in this starter project.

## LinkedIn evidence checklist

- Terraform plan/apply output (hide subscription IDs)
- Azure Resource Group, ACR and AKS overview
- Successful unit test and security scan stages
- Docker image tag in ACR
- Kubernetes pods and service external IP
- Browser showing the running application
- Grafana/Prometheus dashboard (optional extension)

## Suggested project title

Built an End-to-End DevSecOps CI/CD Pipeline on Microsoft Azure using Terraform, Azure DevOps, Docker, ACR, AKS, Checkov, Gitleaks and Trivy.
