"""
Screenshot capture functionality for Nova Voice AI.
"""

import subprocess
import os
from pathlib import Path
import uuid

from backend.core.logger import get_logger

logger = get_logger(__name__)


def take_screenshot() -> str:
    """
    Take a screenshot and return the file path.

    Returns:
        str: Path to the screenshot file, or error message if failed
    """
    try:
        filename = f"/tmp/nova_screen_{uuid.uuid4().hex}.png"

        logger.info("📸 Taking screenshot...")
        result = subprocess.run(
            ["screencapture", "-x", filename],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0 and os.path.exists(filename):
            file_size = os.path.getsize(filename)
            logger.info(f"✅ Screenshot captured: {filename} ({file_size} bytes)")
            return filename
        else:
            error_msg = f"Screen capture failed: {result.stderr.strip()}"
            logger.error(f"❌ {error_msg}")
            return error_msg

    except subprocess.TimeoutExpired:
        error_msg = "Screen capture timed out"
        logger.error(f"⏰ {error_msg}")
        return error_msg
    except FileNotFoundError:
        error_msg = "screencapture command not found (macOS only)"
        logger.error(f"❌ {error_msg}")
        return error_msg
    except Exception as e:
        error_msg = f"Screen capture error: {str(e)}"
        logger.error(f"❌ {error_msg}")
        return error_msg
