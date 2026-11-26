#!/usr/bin/env bash
# Runs UniShare locally for Project 2 / Project 3 testing on http://localhost:3000.
# Uses its own PostgreSQL in Docker (port 55432) seeded by prisma/seed.ts, so testing never touches the real database.
#   qa/project2/run-unishare.sh          start (keeps existing test data)
#   qa/project2/run-unishare.sh --reset  wipe the test database and seed it again (fresh start before a run)
# Needs Docker Desktop, Node and the project .env (ask Rawa; it holds the API keys and is not in git).
set -euo pipefail
cd "$(dirname "$0")/../.."
[ -f .env ] || { echo "Missing .env in $(pwd) - get it from Rawa"; exit 1; }
docker info >/dev/null 2>&1 || { open -a Docker; echo "Waiting for Docker..."; until docker info >/dev/null 2>&1; do sleep 3; done; }

export DATABASE_URL="postgresql://postgres:unishare@localhost:55432/unishare"
if [ "${1:-}" = "--reset" ]; then docker rm -f unishare-pg >/dev/null 2>&1 || true; fi
docker start unishare-pg >/dev/null 2>&1 || docker run -d --name unishare-pg -e POSTGRES_PASSWORD=unishare \
  -e POSTGRES_DB=unishare -p 55432:5432 postgres:16 >/dev/null
until docker exec unishare-pg pg_isready -U postgres >/dev/null 2>&1; do sleep 2; done

[ -d node_modules ] || npm install --no-audit --no-fund
npx prisma generate >/dev/null
npx prisma migrate deploy
if [ "$(docker exec unishare-pg psql -U postgres -d unishare -tAc 'SELECT COUNT(*) FROM "User"')" = "0" ]; then
  npx prisma db seed
fi
echo "UniShare: http://localhost:3000   (seeded accounts in prisma/seed.ts, password admin123)"
exec npx next dev -p 3000
