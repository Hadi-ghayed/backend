
# Assessment & Learning Analytics Backend Service

A backend system for creating and managing exams, maintaining student learning profiles, and generating report cards and exam documents in PDF and Word formats.

## Overview

This repository contains the backend for educational assessment workflows, including exam management, learning profiles, and document generation.

## Key Capabilities

- Exam creation and management
- Student learning profiles
- Report card generation
- Exam document generation in PDF and Word (DOCX) formats
- Background task processing with Celery

## Tech Stack

- Python 3.13
- FastAPI and Uvicorn
- PostgreSQL, SQLAlchemy, and Alembic
- Celery and Redis
- Docker and Docker Compose
- Persian/Arabic text and font support for document rendering

## Local Development Steps

1. Environment Configuration:
Copy .env.example to .env and configure local variables. Never commit secrets or .env to version control.

2. Build and Start Services:
Run: docker compose build
Run: docker compose up -d db redis

3. Database Migrations:
Run database migrations using Alembic with the PostgreSQL driver before serving requests.

4. Start API and Background Worker:
Run: docker compose up -d backend celery_worker
Run: docker compose ps

The API is accessible locally at: http://127.0.0.1:8000/

## Security Notes

- Keep credentials, API keys, and other secrets out of this repository.
- Use deployment secret management for production settings.
- Use a reverse proxy for TLS and access controls in production.
- Database and cache services should not be published directly to external hosts.

## License

Private / Proprietary. All rights reserved.
