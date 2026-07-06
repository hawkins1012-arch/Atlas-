#!/usr/bin/env bash

set -euo pipefail

echo
echo "======================================="
echo " Atlas Release Validation"
echo "======================================="
echo

cd backend

echo "[1/3] Ruff..."
python -m ruff check .

echo "[2/3] mypy..."
python -m mypy .

echo "[3/3] pytest..."
python -m pytest

echo
echo "======================================="
echo " Atlas validation PASSED"
echo "======================================="
