# FastAPI + Docker Swarm boilerplate

Services:

- api         → FastAPI application
- postgres    → PostgreSQL 16
- redis       → Redis 7
- pgadmin     → pgAdmin 4 web interface

## Local development (docker compose)

```bash
docker compose up -d
# or with build:
docker compose up --build -d

## TL;DR
### Initialize repo
git add .
git commit -m "Initial commit: FastAPI + Swarm boilerplate with postgres/redis/pgadmin"

### Local test
docker compose -f docker-compose.yml -f docker-compose.override.yml up -d --build

### Swarm (after you init swarm)
cd swarm
cp .env.example .env
chmod +x stack-deploy.sh ./stack-deploy.sh