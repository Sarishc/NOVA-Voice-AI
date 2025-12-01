"""
macOS automation functions for Nova Voice AI.
"""

import subprocess
import logging
from typing import Optional

from backend.core.logger import get_logger

logger = get_logger(__name__)


def open_app(app_name: str) -> bool:
    """
    Open a macOS application by name.

    Args:
        app_name: Name of the application to open (e.g., "Calendar", "Safari")

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        logger.info(f"📱 Opening application: {app_name}")
        result = subprocess.run(
            ["open", "-a", app_name],
            check=True,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            logger.info(f"✅ Successfully opened: {app_name}")
            return True
        else:
            logger.error(f"❌ Failed to open {app_name}: {result.stderr}")
            return False

    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Command failed for {app_name}: {e}")
        return False
    except subprocess.TimeoutExpired:
        logger.error(f"⏰ Timeout opening {app_name}")
        return False
    except FileNotFoundError:
        logger.error("❌ 'open' command not found (not running on macOS?)")
        return False
    except Exception as e:
        logger.error(f"❌ Unexpected error opening {app_name}: {e}")
        return False


def open_url(url: str) -> bool:
    """
    Open a URL in the default browser.

    Args:
        url: URL to open (e.g., "https://www.google.com")

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        logger.info(f"🌐 Opening URL: {url}")
        result = subprocess.run(
            ["open", url],
            check=True,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            logger.info(f"✅ Successfully opened URL: {url}")
            return True
        else:
            logger.error(f"❌ Failed to open URL {url}: {result.stderr}")
            return False

    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Command failed for URL {url}: {e}")
        return False
    except subprocess.TimeoutExpired:
        logger.error(f"⏰ Timeout opening URL {url}")
        return False
    except FileNotFoundError:
        logger.error("❌ 'open' command not found (not running on macOS?)")
        return False
    except Exception as e:
        logger.error(f"❌ Unexpected error opening URL {url}: {e}")
        return False


def run_applescript(script: str) -> bool:
    """
    Execute an AppleScript command.

    Args:
        script: AppleScript code to execute

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        logger.info("🍎 Executing AppleScript")
        logger.debug(f"Script: {script[:100]}{'...' if len(script) > 100 else ''}")

        result = subprocess.run(
            ["osascript", "-e", script],
            check=True,
            capture_output=True,
            text=True,
            timeout=30  # AppleScript can take longer
        )

        if result.returncode == 0:
            logger.info("✅ AppleScript executed successfully")
            if result.stdout.strip():
                logger.debug(f"Output: {result.stdout.strip()}")
            return True
        else:
            logger.error(f"❌ AppleScript failed: {result.stderr}")
            return False

    except subprocess.CalledProcessError as e:
        logger.error(f"❌ AppleScript command failed: {e}")
        return False
    except subprocess.TimeoutExpired:
        logger.error("⏰ AppleScript execution timed out")
        return False
    except FileNotFoundError:
        logger.error("❌ 'osascript' command not found (not running on macOS?)")
        return False
    except Exception as e:
        logger.error(f"❌ Unexpected error executing AppleScript: {e}")
        return False
