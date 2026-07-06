$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "======================================="
Write-Host " Atlas Release Validation"
Write-Host "======================================="
Write-Host ""

Push-Location backend

try {
    Write-Host "[1/3] Ruff..."
    python -m ruff check .

    Write-Host "[2/3] mypy..."
    python -m mypy .

    Write-Host "[3/3] pytest..."
    python -m pytest

    Write-Host ""
    Write-Host "======================================="
    Write-Host " Atlas validation PASSED"
    Write-Host "======================================="
}
finally {
    Pop-Location
}