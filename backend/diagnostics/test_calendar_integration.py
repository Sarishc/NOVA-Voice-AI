#!/usr/bin/env python3
"""
Google Calendar Integration Diagnostic for Nova Voice AI.

This script tests the Google Calendar OAuth flow and API functionality:
1. Authenticates with Google Calendar (OAuth flow on first run)
2. Lists today's events
3. Creates a test event 10-15 minutes from now
4. Verifies the integration works end-to-end

Usage: python -m backend.diagnostics.test_calendar_integration
"""

import sys
from datetime import datetime, timedelta
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from backend.core.config import settings
from backend.core.logger import get_logger
from backend.integrations.calendar_service import (
    build_calendar_service,
    get_events_for_today,
    create_quick_event
)

logger = get_logger(__name__)


def test_oauth_flow():
    """
    Test OAuth authentication flow.

    Returns:
        bool: True if authentication successful
    """
    logger.info("🔐 Testing Google Calendar OAuth flow...")

    try:
        service = build_calendar_service()
        logger.info("✅ OAuth flow completed successfully")
        return True
    except FileNotFoundError as e:
        logger.error(f"❌ Credentials file not found: {e}")
        logger.info("💡 Please ensure google_credentials.json is placed at the path specified in GOOGLE_CREDENTIALS_PATH")
        return False
    except Exception as e:
        logger.error(f"❌ OAuth flow failed: {e}")
        return False


def test_list_events():
    """
    Test listing today's events.

    Returns:
        bool: True if successful
    """
    logger.info("📅 Testing event listing...")

    try:
        events = get_events_for_today()

        if events:
            logger.info(f"✅ Found {len(events)} events today:")
            for i, event in enumerate(events[:5], 1):  # Show first 5 events
                summary = event.get('summary', 'No title')
                start = event.get('start', 'Unknown time')
                logger.info(f"  {i}. {summary} at {start}")
            if len(events) > 5:
                logger.info(f"  ... and {len(events) - 5} more events")
        else:
            logger.info("✅ No events found for today (this is normal)")

        return True

    except Exception as e:
        logger.error(f"❌ Failed to list events: {e}")
        return False


def test_create_event():
    """
    Test creating a calendar event.

    Returns:
        tuple: (success: bool, event_info: dict or None)
    """
    logger.info("📝 Testing event creation...")

    try:
        # Create event 10 minutes from now, lasting 15 minutes
        now = datetime.utcnow()
        start_time = now + timedelta(minutes=10)
        end_time = start_time + timedelta(minutes=15)

        summary = "Nova Voice AI Test Event"

        logger.info(f"📅 Creating test event: '{summary}' from {start_time} to {end_time}")

        result = create_quick_event(
            summary=summary,
            start_iso=start_time.isoformat() + 'Z',
            end_iso=end_time.isoformat() + 'Z'
        )

        if result.get('created'):
            logger.info("✅ Test event created successfully!")
            logger.info(f"   Event ID: {result.get('event_id')}")
            logger.info(f"   Summary: {result.get('summary')}")
            logger.info(f"   Start: {result.get('start')}")
            logger.info(f"   End: {result.get('end')}")
            logger.info("💡 Check your Google Calendar - you should see the test event!")

            return True, result
        else:
            logger.error(f"❌ Failed to create event: {result.get('error')}")
            return False, None

    except Exception as e:
        logger.error(f"❌ Event creation test failed: {e}")
        return False, None


def cleanup_test_event(event_info):
    """
    Clean up the test event (optional - user can delete manually).

    Args:
        event_info: Event information dict from create_quick_event
    """
    if not event_info or not event_info.get('created'):
        return

    try:
        from googleapiclient.errors import HttpError
        service = build_calendar_service()
        event_id = event_info.get('event_id')

        if event_id:
            logger.info("🧹 Cleaning up test event...")
            service.events().delete(calendarId='primary', eventId=event_id).execute()
            logger.info("✅ Test event cleaned up")

    except Exception as e:
        logger.warning(f"⚠️ Could not clean up test event: {e}")
        logger.info("💡 You can manually delete the 'Nova Voice AI Test Event' from your calendar")


def main():
    """Main diagnostic function."""
    print("📅 Nova Voice AI - Google Calendar Integration Diagnostic")
    print("=" * 60)

    success_count = 0
    total_tests = 3

    # Test 1: OAuth Flow
    print("\n🔐 TEST 1: OAuth Authentication")
    if test_oauth_flow():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")
        print("\n❌ Cannot continue without authentication")
        return 1

    # Test 2: List Events
    print("\n📋 TEST 2: List Today's Events")
    if test_list_events():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Test 3: Create Event
    print("\n📝 TEST 3: Create Test Event")
    event_created, event_info = test_create_event()
    if event_created:
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")

    # Summary
    print("\n" + "=" * 60)
    print(f"📊 RESULTS: {success_count}/{total_tests} tests passed")

    if success_count == total_tests:
        print("🎉 All tests passed! Google Calendar integration is working!")
        print("\n💡 Next steps:")
        print("   1. Check your Google Calendar for the test event")
        print("   2. Try using the agent with calendar commands:")
        print("      - 'What are my events today?'")
        print("      - 'Schedule a meeting tomorrow at 2pm'")
        print("   3. You can manually delete the test event from your calendar")
    else:
        print("❌ Some tests failed. Check the logs above for details.")
        if event_info:
            print("💡 You may want to manually delete any test events created")

    # Optional cleanup
    if event_info and input("\n🧹 Delete the test event automatically? (y/N): ").lower().strip() == 'y':
        cleanup_test_event(event_info)

    return 0 if success_count == total_tests else 1


if __name__ == "__main__":
    sys.exit(main())
