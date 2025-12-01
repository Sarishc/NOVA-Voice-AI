#!/usr/bin/env python3
"""
Nova Voice AI Health Check Diagnostic Script.

This script performs basic health checks on the Nova Voice AI system
without making real external API calls.
"""

import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from backend.api.main import app
from backend.core.config import settings
from backend.core.logger import get_logger

logger = get_logger(__name__)


def check_configuration():
    """Check configuration settings."""
    logger.info("Checking configuration...")

    print("🔧 Configuration Check:")
    print(f"  - OPENAI_API_KEY: {'✅ Set' if settings.OPENAI_API_KEY else '❌ Missing'}")
    print(f"  - GOOGLE_CREDENTIALS_PATH: {settings.GOOGLE_CREDENTIALS_PATH}")
    print(f"  - OFFLINE_MODE: {settings.OFFLINE_MODE}")
    print(f"  - GMAIL_TOKEN_PATH: {settings.GMAIL_TOKEN_PATH}")
    print(f"  - CALENDAR_TOKEN_PATH: {settings.CALENDAR_TOKEN_PATH}")

    return bool(settings.OPENAI_API_KEY)


def check_ping_endpoint():
    """Check if the ping endpoint works."""
    logger.info("Testing ping endpoint...")

    client = TestClient(app)
    try:
        response = client.get("/ping")
        if response.status_code == 200 and response.json() == {"status": "ok"}:
            print("  - Backend ping: ✅ OK")
            return True
        else:
            print(f"  - Backend ping: ❌ FAILED (status: {response.status_code})")
            return False
    except Exception as e:
        print(f"  - Backend ping: ❌ FAILED ({e})")
        return False


def check_agent_endpoint():
    """Check if the agent command endpoint works."""
    logger.info("Testing agent command endpoint...")

    client = TestClient(app)

    # Mock the high-level run_agent function to avoid OpenAI calls
    with patch('backend.api.routes_agent.run_agent') as mock_run_agent:
        mock_run_agent.return_value = "Test response from Nova"

        try:
            response = client.post(
                "/agent/command",
                json={"text": "Hello Nova"}
            )

            if response.status_code == 200:
                data = response.json()
                if "reply" in data and isinstance(data["reply"], str):
                    print("  - Agent endpoint: ✅ OK")
                    return True

            print(f"  - Agent endpoint: ❌ FAILED (status: {response.status_code})")
            return False

        except Exception as e:
            print(f"  - Agent endpoint: ❌ FAILED ({e})")
            return False


def main():
    """Run all health checks."""
    print("🏥 Nova Voice AI Health Check")
    print("=" * 50)

    # Run checks
    config_ok = check_configuration()
    ping_ok = check_ping_endpoint()
    agent_ok = check_agent_endpoint()

    print("\n" + "=" * 50)
    print("📊 Nova Voice AI diagnostic summary:")
    print(f"  - Backend ping: {'✅ OK' if ping_ok else '❌ FAILED'}")
    print(f"  - Agent endpoint: {'✅ OK' if agent_ok else '❌ FAILED'}")
    print(f"  - Config: OPENAI_API_KEY {'✅ set' if config_ok else '❌ missing'}, OFFLINE_MODE={settings.OFFLINE_MODE}")

    # Return appropriate exit code
    if ping_ok and agent_ok:
        print("\n🎉 All core systems operational!")
        return 0
    else:
        print("\n⚠️  Some systems need attention.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
