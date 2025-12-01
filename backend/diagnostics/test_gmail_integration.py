#!/usr/bin/env python3
"""
Gmail Integration Diagnostic for Nova Voice AI.

This script tests the Gmail OAuth flow and API functionality:
1. Authenticates with Gmail (OAuth flow on first run)
2. Fetches unread emails
3. Verifies the integration works end-to-end

Usage: python -m backend.diagnostics.test_gmail_integration
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from backend.core.config import settings
from backend.core.logger import get_logger
from backend.integrations.gmail_service import (
    build_gmail_service,
    get_unread_messages
)

logger = get_logger(__name__)


def test_oauth_flow():
    """
    Test OAuth authentication flow.

    Returns:
        bool: True if authentication successful
    """
    logger.info("🔐 Testing Gmail OAuth flow...")

    try:
        service = build_gmail_service()
        logger.info("✅ OAuth flow completed successfully")
        return True
    except FileNotFoundError as e:
        logger.error(f"❌ Credentials file not found: {e}")
        logger.info("💡 Please ensure gmail_oauth_client.json is placed at the path specified in GOOGLE_CREDENTIALS_PATH")
        return False
    except Exception as e:
        logger.error(f"❌ OAuth flow failed: {e}")
        return False


def test_fetch_unread_emails():
    """
    Test fetching unread emails.

    Returns:
        tuple: (success: bool, emails: list or None)
    """
    logger.info("📧 Testing unread email fetching...")

    try:
        emails = get_unread_messages(limit=5)

        if emails:
            logger.info(f"✅ Found {len(emails)} unread email(s):")
            for i, email in enumerate(emails, 1):
                subject = email.get('subject', '(no subject)')
                sender = email.get('from', 'Unknown sender')
                snippet = email.get('snippet', '')[:80]  # First 80 chars
                date = email.get('date', 'Unknown date')
                
                logger.info(f"  {i}. From: {sender}")
                logger.info(f"     Subject: {subject}")
                logger.info(f"     Date: {date}")
                if snippet:
                    logger.info(f"     Preview: {snippet}...")
                logger.info("")
        else:
            logger.info("✅ No unread emails found (this is normal)")

        return True, emails

    except Exception as e:
        logger.error(f"❌ Failed to fetch unread emails: {e}")
        return False, None


def main():
    """Main diagnostic function."""
    print("📧 Nova Voice AI - Gmail Integration Diagnostic")
    print("=" * 60)

    success_count = 0
    total_tests = 2

    # Test 1: OAuth Flow
    print("\n🔐 TEST 1: OAuth Authentication")
    if test_oauth_flow():
        success_count += 1
        print("   Status: ✅ PASSED")
    else:
        print("   Status: ❌ FAILED")
        print("\n❌ Cannot continue without authentication")
        return 1

    # Test 2: Fetch Unread Emails
    print("\n📋 TEST 2: Fetch Unread Emails")
    success, emails = test_fetch_unread_emails()
    if success:
        success_count += 1
        print("   Status: ✅ PASSED")
        if emails:
            print(f"   Found: {len(emails)} unread email(s)")
        else:
            print("   Found: 0 unread emails")
    else:
        print("   Status: ❌ FAILED")

    # Summary
    print("\n" + "=" * 60)
    print(f"📊 RESULTS: {success_count}/{total_tests} tests passed")

    if success_count == total_tests:
        print("🎉 All tests passed! Gmail integration is working!")
        print("\n💡 Next steps:")
        print("   1. Try using the agent with email commands:")
        print("      - 'Check my emails'")
        print("      - 'Do I have any new messages?'")
        print("      - 'What are my unread emails?'")
    else:
        print("❌ Some tests failed. Check the logs above for details.")

    return 0 if success_count == total_tests else 1


if __name__ == "__main__":
    sys.exit(main())
