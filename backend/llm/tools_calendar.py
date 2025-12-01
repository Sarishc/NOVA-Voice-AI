"""
Calendar management tools for Nova Voice AI agent.
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta

from backend.integrations.calendar_service import get_events_for_today, create_quick_event


def tool_get_today_events() -> str:
    """
    Get today's calendar events and return a formatted string.

    Returns:
        Formatted string of today's events
    """
    try:
        events = get_events_for_today()

        if not events:
            return "You have no events scheduled for today."

        result = "Today's events:\n"
        for i, event in enumerate(events, 1):
            start_time = event['start']
            end_time = event['end']
            summary = event['summary']

            # Format times nicely
            if 'T' in start_time:
                start_formatted = start_time.split('T')[1][:5]  # HH:MM
                end_formatted = end_time.split('T')[1][:5] if 'T' in end_time else "??:??"
                result += f"{i}. {summary} ({start_formatted} - {end_formatted})\n"
            else:
                result += f"{i}. {summary} (all day)\n"

        return result.strip()

    except Exception as e:
        return f"Error retrieving calendar events: {str(e)}"


def tool_create_meeting(title: str, date: str, time: str, duration_minutes: int = 60) -> str:
    """
    Create a calendar meeting/event.

    Args:
        title: Meeting title
        date: Date in YYYY-MM-DD format
        time: Time in HH:MM format
        duration_minutes: Meeting duration in minutes

    Returns:
        Success message or error
    """
    try:
        # Parse date and time
        start_datetime = datetime.fromisoformat(f"{date}T{time}:00")
        end_datetime = start_datetime + timedelta(minutes=duration_minutes)

        # Convert to ISO format with Z suffix for UTC
        start_iso = start_datetime.isoformat() + 'Z'
        end_iso = end_datetime.isoformat() + 'Z'

        # Create the event
        result = create_quick_event(title, start_iso, end_iso)

        if result.get('created'):
            return f"Successfully created meeting '{title}' on {date} at {time} for {duration_minutes} minutes."
        else:
            error = result.get('error', 'Unknown error')
            return f"Failed to create meeting: {error}"

    except ValueError as e:
        return f"Invalid date or time format: {str(e)}"
    except Exception as e:
        return f"Error creating meeting: {str(e)}"


def create_event(title: str, start_time: datetime, duration_minutes: int = 60,
                description: str = None) -> Dict[str, Any]:
    """
    Create a calendar event (legacy function for compatibility).

    Args:
        title: Event title
        start_time: Event start datetime
        duration_minutes: Event duration in minutes
        description: Optional event description

    Returns:
        Dict containing event creation result
    """
    try:
        end_time = start_time + timedelta(minutes=duration_minutes)
        start_iso = start_time.isoformat() + 'Z'
        end_iso = end_time.isoformat() + 'Z'

        result = create_quick_event(title, start_iso, end_iso)

        return {
            "event_id": result.get('event_id'),
            "title": title,
            "start_time": start_iso,
            "end_time": end_iso,
            "success": result.get('created', False)
        }
    except Exception as e:
        return {
            "event_id": None,
            "title": title,
            "start_time": start_time.isoformat(),
            "end_time": (start_time + timedelta(minutes=duration_minutes)).isoformat(),
            "success": False,
            "error": str(e)
        }


def get_events(date=None, days: int = 1) -> List[Dict[str, Any]]:
    """
    Get calendar events for specified date range (legacy function).

    Args:
        date: Date to get events for (default: today)
        days: Number of days to fetch

    Returns:
        List of calendar events
    """
    try:
        # For now, just return today's events
        events = get_events_for_today()
        return [{"title": event["summary"], "start_time": event["start"], "success": True} for event in events]
    except Exception as e:
        return [{"title": f"Error: {str(e)}", "start_time": "error", "success": False}]


def update_event(event_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    """Update event (placeholder for future implementation)."""
    return {"event_id": event_id, "updated_fields": list(updates.keys()), "success": False}


def delete_event(event_id: str) -> Dict[str, Any]:
    """Delete event (placeholder for future implementation)."""
    return {"event_id": event_id, "deleted": False}
