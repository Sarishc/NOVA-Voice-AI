"""
Google Calendar integration service for Nova Voice AI.
"""

import os
from datetime import datetime, timedelta
from typing import List, Dict, Any
from pathlib import Path

import googleapiclient.discovery
import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.errors import HttpError

from backend.core.config import settings
from backend.core.logger import get_logger

logger = get_logger(__name__)

SCOPES = [
    'https://www.googleapis.com/auth/calendar.readonly',
    'https://www.googleapis.com/auth/calendar.events'
]

def build_calendar_service():
    """
    Build and return Google Calendar service using OAuth 2.0 flow.

    Handles token storage and refresh automatically.
    On first run, will open browser for OAuth consent.

    Returns:
        Google Calendar service object

    Raises:
        FileNotFoundError: If credentials file doesn't exist
        Exception: For other authentication errors
    """
    creds = None
    token_path = Path(settings.CALENDAR_TOKEN_PATH)
    credentials_path = Path(settings.GOOGLE_CREDENTIALS_PATH)

    # Check if credentials file exists
    if not credentials_path.exists():
        raise FileNotFoundError(
            f"Google credentials file not found at {credentials_path}. "
            "Please download it from Google Cloud Console and place it at the specified path."
        )

    # Check for existing token
    if token_path.exists():
        try:
            creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
            logger.info("✅ Loaded existing calendar token")
        except Exception as e:
            logger.warning(f"Failed to load existing token: {e}")
            creds = None

    # If no valid credentials, run OAuth flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            logger.info("🔄 Refreshing expired calendar token...")
            try:
                creds.refresh(Request())
                logger.info("✅ Token refreshed successfully")
            except Exception as e:
                logger.warning(f"Failed to refresh token: {e}")
                creds = None

        if not creds:
            logger.info("🔐 Starting OAuth flow for Google Calendar...")
            logger.info("📱 A browser window will open for authentication")

            try:
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(credentials_path), SCOPES
                )
                creds = flow.run_local_server(port=0)
                logger.info("✅ OAuth flow completed successfully")
            except Exception as e:
                logger.error(f"❌ OAuth flow failed: {e}")
                raise

        # Save the credentials for future use
        try:
            with open(token_path, 'w') as token_file:
                token_file.write(creds.to_json())
            logger.info(f"💾 Saved calendar token to {token_path}")
        except Exception as e:
            logger.warning(f"Failed to save token: {e}")

    # Build and return the service
    try:
        service = googleapiclient.discovery.build('calendar', 'v3', credentials=creds)
        logger.info("📅 Google Calendar service initialized")
        return service
    except Exception as e:
        logger.error(f"❌ Failed to build Calendar service: {e}")
        raise

def get_events_for_today() -> List[Dict[str, Any]]:
    """
    Get today's calendar events.

    Returns:
        List of events with start, end, and summary
    """
    try:
        service = build_calendar_service()

        # Get today's date range in UTC
        now = datetime.utcnow()
        start_of_day = datetime(now.year, now.month, now.day)
        end_of_day = start_of_day + timedelta(days=1)

        logger.info(f"📅 Fetching events from {start_of_day.date()}")

        # Query calendar
        events_result = service.events().list(
            calendarId='primary',
            timeMin=start_of_day.isoformat() + 'Z',
            timeMax=end_of_day.isoformat() + 'Z',
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        events = events_result.get('items', [])
        logger.info(f"✅ Found {len(events)} events today")

        # Format events
        formatted_events = []
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            end = event['end'].get('dateTime', event['end'].get('date'))

            formatted_events.append({
                'start': start,
                'end': end,
                'summary': event.get('summary', 'No title')
            })

        return formatted_events

    except HttpError as e:
        logger.error(f"❌ Google Calendar API error: {e}")
        return []
    except Exception as e:
        logger.error(f"❌ Error getting calendar events: {e}")
        return []

def create_quick_event(summary: str, start_iso: str, end_iso: str) -> Dict[str, Any]:
    """
    Create a quick calendar event.

    Args:
        summary: Event title
        start_iso: Start time in ISO format
        end_iso: End time in ISO format

    Returns:
        Dict containing creation result
    """
    try:
        service = build_calendar_service()

        logger.info(f"📝 Creating calendar event: '{summary}'")

        event = {
            'summary': summary,
            'start': {
                'dateTime': start_iso,
                'timeZone': 'UTC',
            },
            'end': {
                'dateTime': end_iso,
                'timeZone': 'UTC',
            }
        }

        created_event = service.events().insert(
            calendarId='primary',
            body=event
        ).execute()

        logger.info(f"✅ Created event: {created_event.get('summary')} (ID: {created_event['id']})")

        return {
            'event_id': created_event['id'],
            'summary': created_event.get('summary'),
            'start': created_event['start'].get('dateTime'),
            'end': created_event['end'].get('dateTime'),
            'created': True
        }

    except HttpError as e:
        logger.error(f"❌ Google Calendar API error: {e}")
        return {
            'created': False,
            'error': str(e)
        }
    except Exception as e:
        logger.error(f"❌ Error creating calendar event: {e}")
        return {
            'created': False,
            'error': str(e)
        }
