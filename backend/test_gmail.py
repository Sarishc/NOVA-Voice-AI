#!/usr/bin/env python3
"""
Test script for Gmail OAuth integration.
"""

from integrations.gmail_service import get_unread_emails, get_gmail_service

def main():
    print("Testing Gmail OAuth integration...")

    try:
        # Test service creation
        print("Creating Gmail service...")
        service = get_gmail_service()
        print("✅ Gmail service created successfully!")

        # Test getting unread emails
        print("Fetching unread emails...")
        emails = get_unread_emails(max_results=5)
        print(f"✅ Retrieved {len(emails)} unread emails")

        if emails:
            print("\n📧 Recent unread emails:")
            for i, email in enumerate(emails, 1):
                print(f"{i}. {email['subject']} - From: {email['from']}")
                if email['snippet']:
                    print(f"   Preview: {email['snippet'][:100]}...")
        else:
            print("📭 No unread emails found")

    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure gmail_oauth_client.json exists in backend/")
        print("2. Enable Gmail API in Google Cloud Console")
        print("3. First run will open browser for OAuth consent")
        return False

    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
