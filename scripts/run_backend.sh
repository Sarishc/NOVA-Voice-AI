#!/usr/bin/env bash

# Nova Voice AI Backend Runner
#
# This script starts the FastAPI backend server for Nova Voice AI.
#
# Usage:
#   chmod +x scripts/run_backend.sh
#   ./scripts/run_backend.sh
#
# The server will be available at: http://127.0.0.1:8000
# API documentation at: http://127.0.0.1:8000/docs
#
# This script can be called from the project root or from start_nova.sh

set -e  # Exit on any error

# Ensure we're in the project root (or at least can find .venv)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Change to project root if not already there
if [ "$(pwd)" != "$PROJECT_ROOT" ]; then
    cd "$PROJECT_ROOT" || {
        echo "❌ Failed to change to project root: $PROJECT_ROOT"
        exit 1
    }
fi

echo "🚀 Nova backend starting on http://127.0.0.1:8000"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Run ./scripts/dev_setup.sh first."
    exit 1
fi

# Activate virtual environment if not already active
if [ -z "$VIRTUAL_ENV" ]; then
    source .venv/bin/activate
fi

# Set PYTHONPATH to ensure backend imports work
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

echo "📚 API documentation: http://127.0.0.1:8000/docs"
echo ""

# Start the server (this will run until stopped)
uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8000
