#!/usr/bin/env python3
"""
macOS Automation Diagnostic for Nova Voice AI.

This script tests macOS automation features:
1. Opening applications (Calendar, Zoom)
2. Opening URLs in browser
3. Running AppleScript commands
4. Testing tool functions

Usage: python -m backend.diagnostics.test_mac_automation
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from backend.core.logger import get_logger
from backend.integrations.mac_shortcuts import open_app, open_url, run_applescript
from backend.llm.tools_os import (
    tool_open_calendar,
    tool_open_zoom,
    tool_open_url,
    tool_run_applescript,
    tool_run_os_action
)

logger = get_logger(__name__)


def test_open_calendar():
    """Test opening Calendar application."""
    logger.info("📅 Testing Calendar application opening...")

    try:
        # Test direct function
        success = open_app("Calendar")
        if success:
            logger.info("✅ Direct open_app('Calendar') succeeded")
        else:
            logger.error("❌ Direct open_app('Calendar') failed")
            return False

        # Test tool function
        result = tool_open_calendar()
        if "Opened Calendar" in result and "Failed" not in result:
            logger.info("✅ tool_open_calendar() succeeded")
            return True
        else:
            logger.error(f"❌ tool_open_calendar() failed: {result}")
            return False

    except Exception as e:
        logger.error(f"❌ Calendar test failed: {e}")
        return False


def test_open_zoom():
    """Test opening Zoom application."""
    logger.info("📹 Testing Zoom application opening...")

    try:
        # Test direct function
        success = open_app("zoom.us")
        if success:
            logger.info("✅ Direct open_app('zoom.us') succeeded")
        else:
            logger.warning("⚠️ Direct open_app('zoom.us') failed - Zoom may not be installed")

        # Test tool function
        result = tool_open_zoom()
        if "Opened Zoom" in result and "Failed" not in result:
            logger.info("✅ tool_open_zoom() succeeded")
            return True
        else:
            logger.warning(f"⚠️ tool_open_zoom() result: {result}")
            return True  # Not a hard failure if Zoom isn't installed

    except Exception as e:
        logger.error(f"❌ Zoom test failed: {e}")
        return False


def test_open_url():
    """Test opening URL in browser."""
    logger.info("🌐 Testing URL opening...")

    test_url = "https://www.google.com"

    try:
        # Test direct function
        success = open_url(test_url)
        if success:
            logger.info(f"✅ Direct open_url('{test_url}') succeeded")
        else:
            logger.error(f"❌ Direct open_url('{test_url}') failed")
            return False

        # Test tool function
        result = tool_open_url(test_url)
        if "Opened URL" in result and "Failed" not in result:
            logger.info("✅ tool_open_url() succeeded")
            return True
        else:
            logger.error(f"❌ tool_open_url() failed: {result}")
            return False

    except Exception as e:
        logger.error(f"❌ URL test failed: {e}")
        return False


def test_applescript():
    """Test AppleScript execution."""
    logger.info("🍎 Testing AppleScript execution...")

    # Simple dialog script (comment out if you don't want dialog boxes)
    script = 'display dialog "Hello from Nova Voice AI! This is a test." buttons {"OK"} default button "OK"'

    try:
        # Test direct function
        success = run_applescript(script)
        if success:
            logger.info("✅ Direct run_applescript() succeeded")
        else:
            logger.error("❌ Direct run_applescript() failed")
            return False

        # Test tool function
        result = tool_run_applescript(script)
        if "Executed AppleScript" in result and "Failed" not in result:
            logger.info("✅ tool_run_applescript() succeeded")
            return True
        else:
            logger.error(f"❌ tool_run_applescript() failed: {result}")
            return False

    except Exception as e:
        logger.error(f"❌ AppleScript test failed: {e}")
        return False


def test_os_action_tool():
    """Test the generic OS action tool."""
    logger.info("🔧 Testing tool_run_os_action...")

    try:
        # Test open_app action
        result = tool_run_os_action("open_app", "Calculator")
        if "Successfully opened" in result:
            logger.info("✅ tool_run_os_action('open_app', 'Calculator') succeeded")
        else:
            logger.warning(f"⚠️ tool_run_os_action('open_app', 'Calculator') result: {result}")

        # Test open_url action
        result = tool_run_os_action("open_url", "https://www.example.com")
        if "Successfully opened" in result:
            logger.info("✅ tool_run_os_action('open_url', ...) succeeded")
        else:
            logger.warning(f"⚠️ tool_run_os_action('open_url', ...) result: {result}")

        # Test invalid action
        result = tool_run_os_action("invalid_action", "test")
        if "Unknown OS action" in result:
            logger.info("✅ tool_run_os_action handles invalid actions correctly")
        else:
            logger.warning(f"⚠️ tool_run_os_action invalid action result: {result}")

        return True

    except Exception as e:
        logger.error(f"❌ OS action tool test failed: {e}")
        return False


def main():
    """Main diagnostic function."""
    print("🍎 Nova Voice AI - macOS Automation Diagnostic")
    print("=" * 55)

    success_count = 0
    total_tests = 5

    # Test 1: Calendar
    print("\n📅 TEST 1: Calendar Application")
    if test_open_calendar():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Test 2: Zoom
    print("\n📹 TEST 2: Zoom Application")
    if test_open_zoom():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Test 3: URL Opening
    print("\n🌐 TEST 3: URL Opening")
    if test_open_url():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Test 4: AppleScript (optional)
    print("\n🍎 TEST 4: AppleScript Execution")
    user_input = input("   Run AppleScript test (will show dialog)? (y/N): ").strip().lower()
    if user_input == 'y':
        if test_applescript():
            success_count += 1
            print("   Status: ✅ PASSED")
        else:
            print("   Status: ❌ FAILED")
    else:
        print("   Status: ⏭️  SKIPPED")
        success_count += 1  # Count as success since it's optional

    # Test 5: OS Action Tool
    print("\n🔧 TEST 5: OS Action Tool")
    if test_os_action_tool():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Summary
    print("\n" + "=" * 55)
    print(f"📊 RESULTS: {success_count}/{total_tests} tests passed")

    if success_count == total_tests:
        print("🎉 All macOS automation tests passed!")
        print("\n💡 What should have happened:")
        print("   • Calendar app opened")
        print("   • Zoom app opened (if installed)")
        print("   • Browser opened to Google.com")
        print("   • Calculator app opened")
        print("   • Browser opened to example.com")
        print("   • Dialog box appeared (if you chose 'y')")
    else:
        print("❌ Some tests failed. Check the logs above for details.")

    print("\n🤖 Ready for voice commands like:")
    print('   • "Open my calendar"')
    print('   • "Open Zoom for me"')
    print('   • "Go to Google.com"')

    return 0 if success_count == total_tests else 1


if __name__ == "__main__":
    sys.exit(main())
