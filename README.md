# Azure CI/CD Pipeline

This project builds toward an end-to-end CI/CD pipeline for a FastAPI application, automating its build, tests, and deployment to Azure.

## Endpoints

| Method and path | Returns |
| --- | --- |
| `GET /` | `{"message": "Welcome!"}` |
| `GET /health` | `{"status": "ok"}` |
| `GET /version` | JSON containing the app version string |


## Run locally

Clone the repository and enter its directory:

```bash
git clone https://github.com/MohabAhmedUDE/azure-cicd-pipeline.git
cd azure-cicd-pipeline
```

On Ubuntu, create and activate a virtual environment, install dependencies, and start the app:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

The app is then available at `http://127.0.0.1:8000`. The `--reload` option is for development only.

## Run the tests

```bash
python -m pytest
```

## Status

- **Stage 1: Done** - FastAPI app, endpoints, and tests.
- **Stage 2: Planned** - Docker.
- **Stage 3: Planned** - GitHub Actions CI.
- **Stage 4: Planned** - Local Kubernetes with Minikube or kind.
- **Stage 5: Planned** - Azure Container Registry (ACR) and Azure Kubernetes Service (AKS).
- **Stage 6: Planned** - Introduce Terraform, Helm, Trivy, Prometheus, and Grafana one at a time.
- **Stage 7: Planned** - Portfolio materials, including an architecture diagram and screenshots.
