#!/bin/bash
set -euo pipefail

export PYTHONPATH=.
uvicorn app.api.main:app --host 0.0.0.0 --port 8000
