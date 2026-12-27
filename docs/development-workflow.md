# Development Workflow

## 1. Application Architecture

The application uses the following development architecture:

React + Vite Frontend (5173)
        |
        v
Vite Proxy (/api)
        |
        v
FastAPI Backend (8000)
        |
        v
PostgreSQL Port Forward (15432)
        |
        v
Kubernetes PostgreSQL Service
        |
        v
PostgreSQL Pod (5432)

## 2. Starting the Environment

### PostgreSQL

Verify PostgreSQL:

kubectl get pods -n kubernetes-mastery
kubectl get svc -n kubernetes-mastery

Start port forwarding in a dedicated terminal:

kubectl port-forward -n kubernetes-mastery service/postgresql 15432:5432

Keep this terminal open.

### Backend

Start FastAPI only if it is not already running:

cd ~/Kubernetes-Mastery/backend
source .venv/bin/activate
uvicorn app.main:app --host 127.0.0.1 --port 8000

### Frontend

In another terminal:

cd ~/Kubernetes-Mastery/frontend
npm run dev

## 3. Health Checks

Backend:

curl http://127.0.0.1:8000/health

Database connectivity:

curl http://127.0.0.1:8000/health/database

Frontend API proxy:

curl http://127.0.0.1:5173/api/health

Frontend database connectivity:

curl http://127.0.0.1:5173/api/health/database

## 4. Frontend Validation

cd ~/Kubernetes-Mastery/frontend
npm run lint
npm run build

## 5. Git Workflow

From the project root:

git status
git diff --check
git add frontend/vite.config.js docs/development-workflow.md
git diff --cached --check
git diff --cached

Review all staged changes before committing.

## 6. Troubleshooting

- If port 8000 is occupied, check whether FastAPI is already running.
- If database connectivity fails, verify PostgreSQL and its port-forward.
- If frontend API requests fail, check the Vite proxy configuration.
- Never commit backend/.env or database credentials.
- Do not expose development ports publicly.

## 7. Future Kubernetes Deployment

When FastAPI runs inside Kubernetes, use the PostgreSQL service DNS:

postgresql.kubernetes-mastery.svc.cluster.local:5432
