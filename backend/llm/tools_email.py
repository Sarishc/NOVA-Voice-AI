"""
Email management tools for Nova Voice AI agent.
"""

from typing import Dict, Any, List

from backend.integrations.gmail_service import get_unread_emails


def tool_get_latest_emails() -> str:
    """
    Get latest unread emails and return formatted summary.

    Returns:
        Formatted string of latest emails with subject and snippet
    """
    try:
        emails = get_unread_emails(max_results=5)

        if not emails:
            return "You have no unread emails."

        result = "Your latest unread emails:\n"
        for i, email in enumerate(emails, 1):
            subject = email.get('subject', 'No Subject')
            sender = email.get('from', 'Unknown')
            snippet = email.get('snippet', '')[:100]  # Truncate snippet

            result += f"{i}. From: {sender}\n"
            result += f"   Subject: {subject}\n"
            if snippet:
                result += f"   Preview: {snippet}...\n"
            result += "\n"

        return result.strip()

    except Exception as e:
        return f"Error retrieving emails: {str(e)}"


def send_email(to: str, subject: str, body: str, cc=None) -> Dict[str, Any]:
    """Send email (placeholder for future implementation)."""
    return {"message_id": "placeholder", "sent": False}


def read_emails(unread_only: bool = True, limit: int = 10) -> List[Dict[str, Any]]:
    """Read emails (placeholder - use tool_get_latest_emails instead)."""
    return []


def search_emails(query: str, limit: int = 20) -> List[Dict[str, Any]]:
    """Search emails (placeholder for future implementation)."""
    return []


def mark_as_read(message_id: str) -> Dict[str, Any]:
    """Mark email as read (placeholder for future implementation)."""
    return {"message_id": message_id, "marked_read": False}
