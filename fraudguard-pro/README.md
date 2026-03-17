# FraudGuard Pro

FraudGuard is a full-stack **Data Analytics Based Fraud Detection System for Financial Transactions**.

## Architecture
- **Backend:** FastAPI + SQLAlchemy + PostgreSQL + Redis + JWT + RBAC + rate limiting
- **ML Engine:** Scikit-learn RandomForest + XGBoost + IsolationForest-based training pipeline
- **Streaming:** Kafka producer/consumer simulation (every 2 seconds)
- **Frontend:** React + Tailwind CSS + Chart.js dashboard
- **DevOps:** Docker + Docker Compose

## Project Structure
```
fraudguard-pro/
  backend/
  frontend/
  database/
  docker/
```

## Backend Endpoints
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/request-otp`
- `POST /auth/verify-otp`
- `GET /transactions`
- `POST /transactions`
- `POST /fraud/predict`
- `GET /alerts`
- `GET /analytics`

## Quick Start
1. Copy env file:
   ```bash
   cp backend/.env.example backend/.env
   ```
2. Start services:
   ```bash
   docker compose -f docker/docker-compose.yml up --build
   ```
3. Backend: http://localhost:8000/docs
4. Frontend: http://localhost:5173

## ML Training
Run model training from backend directory:
```bash
python -m app.ml.train_model
```

## Kafka Simulation
Run stream workers (inside backend container):
```bash
python -m app.kafka.producer
python -m app.kafka.consumer
```

## Security Features
- Password hashing with bcrypt
- JWT access + refresh tokens
- OTP activation with 5-minute expiry in Redis
- RBAC (`admin`, `analyst`, `user`)
- Request rate limiting
- Pydantic input validation

## Notes
- Email sending is mocked through logging (`email_service.py`) and can be replaced with SMTP provider integration.
- Alerts are generated when `risk_score > 0.8`.
