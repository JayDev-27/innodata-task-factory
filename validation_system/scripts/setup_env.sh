#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

echo "Creating a Python 3.12 virtual environment"
cd "${PROJECT_ROOT}"
uv venv --python 3.12 .venv
uv pip install --python .venv -r requirements-validation.txt

"${PROJECT_ROOT}/.venv/bin/harbor" --version
"${PROJECT_ROOT}/.venv/bin/pytest" --version
docker info --format '{{.ServerVersion}}'
docker compose version
docker buildx version
