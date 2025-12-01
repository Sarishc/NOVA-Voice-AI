#!/usr/bin/env bash

# Nova Voice AI CLI Runner
#
# This script starts the voice-controlled CLI interface for Nova Voice AI.
#
# Usage:
#   chmod +x scripts/run_cli.sh
#   ./scripts/run_cli.sh
#
# Prerequisites:
#   - Backend server must be running (run ./scripts/run_backend.sh first)
#   - .env file must be configured with API keys
#   - Microphone access granted on macOS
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

echo "🎙️ Starting Nova Voice CLI. Make sure the backend is running."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Run ./scripts/dev_setup.sh first."
    exit 1
fi

# Check if backend is running (non-blocking - just warn if not ready)
if ! curl -s http://127.0.0.1:8000/ping > /dev/null 2>&1; then
    echo "⚠️  Warning: Backend server doesn't appear to be running on http://127.0.0.1:8000"
    echo "💡 The CLI will start anyway, but commands may fail until the backend is ready."
    echo ""
fi

# Activate virtual environment if not already active
if [ -z "$VIRTUAL_ENV" ]; then
    source .venv/bin/activate
fi

# Set PYTHONPATH to ensure backend imports work
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

echo "🎤 Voice interface ready!"
echo "💡 Say commands like:"
echo "   • 'What's on my calendar today?'"
echo "   • 'Open Zoom for me'"
echo "   • 'Check my emails'"
echo "   • 'What's on my screen?'"
echo "🛑 Type 'q' or press Ctrl+C to quit"
echo ""

# Start the CLI (this will run until user quits)
python nova_voice_cli.py
