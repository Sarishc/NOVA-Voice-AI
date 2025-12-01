#!/usr/bin/env bash

# Nova Voice AI Master Launcher
#
# This script launches Nova Voice AI end-to-end:
# 1. Changes to the project directory
# 2. Activates the virtual environment
# 3. Starts the FastAPI backend server in the background
# 4. Waits for the backend to initialize
# 5. Starts the voice CLI interface in the foreground
#
# Usage:
#   chmod +x start_nova.sh
#   ./start_nova.sh
#
# To stop:
#   Press Ctrl+C (will stop CLI, backend continues)
#   Or find and kill the backend process separately

set -e  # Exit on any error

# Project directory
PROJECT_DIR="/Users/sarish/Downloads/Projects/NOVA-Voice-AI"

echo "🚀 Nova Voice AI - Master Launcher"
echo "===================================="

# Step 1: Change to project directory
echo "📁 Changing to project directory..."
if [ ! -d "$PROJECT_DIR" ]; then
    echo "❌ Project directory not found: $PROJECT_DIR"
    exit 1
fi

cd "$PROJECT_DIR" || {
    echo "❌ Failed to change to project directory: $PROJECT_DIR"
    exit 1
}
echo "✅ Project directory: $(pwd)"

# Step 2: Check and activate virtual environment
echo "🔄 Checking virtual environment..."
if [ ! -f ".venv/bin/activate" ]; then
    echo "❌ Virtualenv .venv not found. Run ./scripts/dev_setup.sh first."
    exit 1
fi

source .venv/bin/activate
echo "✅ Virtual environment activated"

# Step 3: Check that required scripts exist
if [ ! -f "scripts/run_backend.sh" ]; then
    echo "❌ Backend script not found: scripts/run_backend.sh"
    exit 1
fi

if [ ! -f "scripts/run_cli.sh" ]; then
    echo "❌ CLI script not found: scripts/run_cli.sh"
    exit 1
fi

# Step 4: Start backend in background
echo ""
echo "🚀 Starting Nova backend..."
echo "   (Running in background - check logs above for status)"
echo ""

# Start backend in background, redirecting output
./scripts/run_backend.sh > /tmp/nova_backend.log 2>&1 &
BACKEND_PID=$!

echo "✅ Backend started (PID: $BACKEND_PID)"
echo "   Logs: tail -f /tmp/nova_backend.log"

# Step 5: Wait for backend to start
echo "⏳ Waiting for backend to initialize..."
sleep 5

# Step 6: Check if backend is responding
if ! curl -s http://127.0.0.1:8000/ping > /dev/null 2>&1; then
    echo "⚠️  Warning: Backend may not be ready yet"
    echo "   Continuing anyway - it may start shortly..."
else
    echo "✅ Backend is responding"
fi

# Step 7: Start CLI in foreground
echo ""
echo "🎙️ Starting Nova Voice CLI..."
echo "===================================="
echo ""

# Start CLI (this runs in foreground)
./scripts/run_cli.sh

# When CLI exits, we're done
echo ""
echo "👋 Nova Voice AI session ended"
echo "💡 Backend is still running (PID: $BACKEND_PID)"
echo "   To stop it: kill $BACKEND_PID"
