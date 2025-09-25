# Book Review API (Full - FastAPI)

This project is a full Book Review API suitable for the SIT753/SIT223 DevOps pipeline assignment.
It includes:

- FastAPI backend with SQLModel (SQLite by default, Postgres recommended for production)
- JWT-based authentication
- CRUD for books and reviews
- OpenAPI docs
- Unit & integration tests (pytest)
- Dockerfile and docker-compose for local/dev
- Jenkinsfile with stages: Checkout, Build, Test, CodeQuality (SonarQube), Security (Bandit/Trivy), Deploy, Release, Monitoring
- Prometheus metrics endpoint via prometheus-fastapi-instrumentator

## Quick start (local dev)
1. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
2. Run the app:
```bash
uvicorn app.main:app --reload --port 8000
```
3. Visit OpenAPI: http://localhost:8000/docs
4. Run tests:
```bash
pytest -q
```

## Notes for CI/CD & HD assignment
- `Jenkinsfile` demonstrates how to build, test, run SonarQube scanner, Bandit and Trivy, push Docker image, and deploy via docker-compose.
- For SonarQube, Bandit, Trivy, and Docker Hub you will need to configure credentials in Jenkins (shown as env vars).
