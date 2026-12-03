#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"


# Execute the python validation orchestrator inside our Python 3.12 virtualenv
exec "${PROJECT_ROOT}/.venv/bin/python" "${SCRIPT_DIR}/validate_all.py" "$@"
