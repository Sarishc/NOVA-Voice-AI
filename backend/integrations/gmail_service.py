import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# 👇 THIS is where you "add scopes"
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    # If later you want send/modify:
    # "https://www.googleapis.com/auth/gmail.modify",
    # "https://www.googleapis.com/auth/gmail.send",
]

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # points to backend/
CLIENT_SECRET_FILE = os.path.join(BASE_DIR, "gmail_oauth_client.json")
TOKEN_FILE = os.path.join(BASE_DIR, "gmail_token.json")

def get_gmail_service():
    """
    Returns an authenticated Gmail API client using OAuth2 for your personal Gmail.
    First run will open a browser and ask you to sign in + Allow access.
    """
    creds = None

    # Load existing token if we already authorized before
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If no (valid) credentials, start OAuth flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRET_FILE, SCOPES
            )
            # Opens a browser window on first run
            creds = flow.run_local_server(port=0)

        # Save the token for next time
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)
    return service

def get_unread_emails(max_results: int = 10):
    """
    Returns a list of unread email summaries from your inbox.
    """
    gmail = get_gmail_service()

    result = gmail.users().messages().list(
        userId="me",
        labelIds=["UNREAD"],
        maxResults=max_results,
    ).execute()

    messages = result.get("messages", [])
    emails = []

    for m in messages:
        full_msg = gmail.users().messages().get(
            userId="me",
            id=m["id"],
            format="metadata",
            metadataHeaders=["Subject", "From", "Date"],
        ).execute()

        headers = {h["name"]: h["value"] for h in full_msg["payload"]["headers"]}

        emails.append(
            {
                "id": m["id"],
                "subject": headers.get("Subject", "(no subject)"),
                "from": headers.get("From", ""),
                "date": headers.get("Date", ""),
                "snippet": full_msg.get("snippet", ""),
            }
        )

    return emails


# Aliases for consistency with calendar_service naming
def build_gmail_service():
    """
    Build and return Gmail service (alias for get_gmail_service).
    
    Returns:
        Gmail API service object
    """
    return get_gmail_service()


def get_unread_messages(limit: int = 5):
    """
    Get unread messages (alias for get_unread_emails).
    
    Args:
        limit: Maximum number of messages to return
        
    Returns:
        List of email dictionaries
    """
    return get_unread_emails(max_results=limit)
