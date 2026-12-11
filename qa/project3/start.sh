#!/usr/bin/env bash
# One command for Project 3: starts UniShare on http://localhost:3000 with the test data. Leave this Terminal open.
set -euo pipefail
cd "$(dirname "$0")/../.."
[ -f .env ] || { echo "Missing .env in $(pwd) - get it from Rawa"; exit 1; }
docker info >/dev/null 2>&1 || { open -a Docker; echo "Waiting for Docker..."; until docker info >/dev/null 2>&1; do sleep 3; done; }
export DATABASE_URL="postgresql://postgres:unishare@localhost:55432/unishare"
docker start unishare-pg >/dev/null 2>&1 || docker run -d --name unishare-pg -e POSTGRES_PASSWORD=unishare \
  -e POSTGRES_DB=unishare -p 55432:5432 postgres:16 >/dev/null
until docker exec unishare-pg psql -U postgres -d unishare -c 'select 1' >/dev/null 2>&1; do sleep 2; done
[ -d node_modules ] || npm install --no-audit --no-fund
npx prisma generate >/dev/null
npx prisma migrate deploy
[ "$(docker exec unishare-pg psql -U postgres -d unishare -tAc 'SELECT COUNT(*) FROM "User"')" != "0" ] || npx prisma db seed
qa/project3/reset-data.sh
[ -f .next/BUILD_ID ] || npx next build
echo "UniShare is ready: http://localhost:3000"
exec npx next start -p 3000
