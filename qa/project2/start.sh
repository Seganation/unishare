#!/usr/bin/env bash
# One command for Project 2: starts TestLink (http://localhost:8090) + plan, then UniShare (http://localhost:3000).
set -euo pipefail
cd "$(dirname "$0")/../.."
git pull --rebase -q || true
./qa/testlink/setup.sh
python3 -I qa/testlink/scripts/p2_plan.py
exec ./qa/project2/run-unishare.sh "$@"
