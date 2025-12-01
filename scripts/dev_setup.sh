#!/usr/bin/env bash

# Nova Voice AI Development Setup Script
#
# This script sets up the Python virtual environment and installs dependencies.
#
# Usage:
#   chmod +x scripts/dev_setup.sh
#   ./scripts/dev_setup.sh
#
# Requirements:
#   - Python 3.11+ installed
#   - macOS (for native TTS and automation features)

set -e  # Exit on any error

echo "🚀 Setting up Nova Voice AI development environment..."

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+ first."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
if [[ "$(printf '%s\n' "$PYTHON_VERSION" "3.11" | sort -V | head -n1)" != "3.11" ]]; then
    echo "❌ Python 3.11+ is required. Current version: $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION found"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r backend/requirements.txt

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Copy .env.example to .env and configure your API keys"
echo "2. Run ./scripts/run_backend.sh to start the server"
echo "3. In another terminal, run ./scripts/run_cli.sh to start the voice interface"
echo ""
echo "Happy coding with Nova Voice AI! 🤖"
