## Setup
powershell:
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -r requirements.txt

## Run checks
    python -m ruff check src
    python -m mypy src