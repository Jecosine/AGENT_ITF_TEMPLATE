#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: $0 <new_project_path>"
  echo "Example: $0 /path/to/new-agent-service"
  exit 1
fi

TARGET="$1"
TEMPLATE_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ -e "$TARGET" ]; then
  echo "Target already exists: $TARGET"
  exit 1
fi

mkdir -p "$TARGET"

rsync -a \
  --exclude '.git' \
  --exclude '.venv' \
  --exclude 'tests/__pycache__' \
  --exclude '*.pyc' \
  "$TEMPLATE_DIR/" "$TARGET/"

rm -rf "$TARGET/.env"

cat <<INFO
Scaffold created at: $TARGET
Next steps:
  1) cd $TARGET
  2) pip install -r requirements.txt
  3) uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
INFO
