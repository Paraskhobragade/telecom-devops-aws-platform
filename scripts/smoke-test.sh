
#!/bin/bash

set -euo pipefail

BASE_URL="${1:-http://localhost:5000}"

echo "Checking application availability..."
curl -fsS --max-time 10 "$BASE_URL/"
echo

echo "Checking application health..."
curl -fsS --max-time 10 "$BASE_URL/health" |
  python3 -c 'import json,sys; assert json.load(sys.stdin)["status"] == "healthy"'

echo "Checking trouble ticket API..."
curl -fsS --max-time 10 "$BASE_URL/api/tickets"
echo

echo "All smoke checks passed successfully."

