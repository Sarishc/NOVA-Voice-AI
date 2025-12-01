"""
Operating system control tools for Nova Voice AI agent.
"""

from typing import Dict, Any, List, Optional
from backend.integrations.mac_shortcuts import open_app, open_url, run_applescript
from backend.vision.screenshot import take_screenshot
from backend.vision.vision_analyzer import analyze_screenshot
import logging

logger = logging.getLogger(__name__)


def tool_run_os_action(action: str, target: str | None = None) -> str:
    """
    Run an OS automation action.

    Args:
        action: The action to perform ("open_app", "open_url", "run_applescript")
        target: The target for the action (app name, URL, or AppleScript)

    Returns:
        str: Success or error message
    """
    try:
        if action == "open_app" and target:
            success = open_app(target)
            if success:
                return f"Successfully opened application: {target}"
            else:
                return f"Failed to open application: {target}"

        elif action == "open_url" and target:
            success = open_url(target)
            if success:
                return f"Successfully opened URL: {target}"
            else:
                return f"Failed to open URL: {target}"

        elif action == "run_applescript" and target:
            success = run_applescript(target)
            if success:
                return "Successfully executed AppleScript command"
            else:
                return "Failed to execute AppleScript command"

        else:
            return f"Unknown OS action '{action}' or missing target"

    except Exception as e:
        logger.error(f"Error in tool_run_os_action: {e}")
        return f"Error performing OS action '{action}': {str(e)}"


def tool_open_zoom() -> str:
    """Open Zoom application."""
    success = open_app("zoom.us")
    if success:
        return "Opened Zoom application."
    else:
        return "Failed to open Zoom application."


def tool_open_calendar() -> str:
    """Open Calendar application."""
    success = open_app("Calendar")
    if success:
        return "Opened Calendar application."
    else:
        return "Failed to open Calendar application."


def tool_open_url(url: str) -> str:
    """Open a URL in the default browser."""
    success = open_url(url)
    if success:
        return f"Opened URL: {url}"
    else:
        return f"Failed to open URL: {url}"


def tool_open_spotify() -> str:
    """Open Spotify application."""
    success = open_app("Spotify")
    if success:
        return "Opened Spotify application."
    else:
        return "Failed to open Spotify application."


def tool_open_slack() -> str:
    """Open Slack application."""
    success = open_app("Slack")
    if success:
        return "Opened Slack application."
    else:
        return "Failed to open Slack application."


def tool_open_terminal() -> str:
    """Open Terminal application."""
    success = open_app("Terminal")
    if success:
        return "Opened Terminal application."
    else:
        return "Failed to open Terminal application."


def tool_run_applescript(script: str) -> str:
    """Execute an AppleScript command."""
    success = run_applescript(script)
    if success:
        return "Executed AppleScript command."
    else:
        return "Failed to execute AppleScript command."


def tool_analyze_screen() -> str:
    """Take a screenshot and analyze what's on the screen using AI vision."""
    try:
        # Take screenshot
        screenshot_result = take_screenshot()

        # Check if screenshot was successful (path starts with /)
        if screenshot_result.startswith('/'):
            # Analyze with AI vision
            analysis = analyze_screenshot(screenshot_result)

            # Clean up screenshot file
            import os
            try:
                os.unlink(screenshot_result)
            except OSError:
                pass  # Ignore cleanup errors

            return f"Screen analysis: {analysis}"
        else:
            # Screenshot failed, return the error
            return f"Screen analysis failed: {screenshot_result}"

    except Exception as e:
        return f"Failed to analyze screen: {str(e)}"


# Legacy functions for compatibility
def run_command(command: str, cwd: Optional[str] = None) -> Dict[str, Any]:
    """Execute a system command (placeholder)."""
    return {
        "command": command,
        "exit_code": -1,
        "stdout": "Not implemented",
        "stderr": "Use tool_run_applescript for macOS automation"
    }


def open_application(app_name: str) -> Dict[str, Any]:
    """Open an application (placeholder - use specific tool functions)."""
    return {"app_name": app_name, "opened": False, "message": "Use specific tool functions like tool_open_zoom()"}


def get_system_info() -> Dict[str, Any]:
    """Get system info (placeholder)."""
    return {
        "os": "macOS",
        "version": "Not implemented",
        "memory": "Not implemented",
        "disk": "Not implemented"
    }


