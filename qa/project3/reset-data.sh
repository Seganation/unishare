#!/usr/bin/env bash
# Run before every Katalon run: puts the test data back to the start.
set -euo pipefail
docker exec -i unishare-pg psql -q -v ON_ERROR_STOP=1 -U postgres -d unishare < "$(dirname "$0")/reset-data.sql"
echo "Test data is ready. You can run your Katalon suite now."
