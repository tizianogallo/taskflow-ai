"""
Gmail integration — fetches and parses recent emails.
"""

import base64
import os
from datetime import datetime, timedelta, timezone
from typing import Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/calendar.readonly",
]


def get_google_credentials(token_path: str = "token.json", creds_path: str = "credentials.json") -> Credentials:
    """Authenticate and return Google API credentials."""
    creds = None

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, "w") as token:
            token.write(creds.to_json())

    return creds


def fetch_recent_emails(creds: Credentials, max_results: int = 15, hours_back: int = 24) -> list[dict]:
    """
    Fetch recent emails from Gmail within the last `hours_back` hours.

    Returns a list of dicts with keys: id, subject, sender, snippet, date, body_preview.
    """
    service = build("gmail", "v1", credentials=creds)

    # Build the date query
    since = datetime.now(timezone.utc) - timedelta(hours=hours_back)
    query = f"after:{int(since.timestamp())} -category:promotions -category:social"

    results = service.users().messages().list(
        userId="me", q=query, maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    emails = []

    for msg in messages:
        detail = service.users().messages().get(
            userId="me", messageId=msg["id"], format="full"
        ).execute()

        headers = {h["name"]: h["value"] for h in detail["payload"]["headers"]}
        body_preview = _extract_body(detail["payload"])

        emails.append({
            "id": msg["id"],
            "subject": headers.get("Subject", "(No subject)"),
            "sender": headers.get("From", "Unknown"),
            "date": headers.get("Date", ""),
            "snippet": detail.get("snippet", ""),
            "body_preview": body_preview[:500] if body_preview else detail.get("snippet", ""),
        })

    return emails


def _extract_body(payload: dict) -> Optional[str]:
    """Recursively extract plain-text body from email payload."""
    if payload.get("mimeType") == "text/plain":
        data = payload.get("body", {}).get("data", "")
        if data:
            return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

    for part in payload.get("parts", []):
        result = _extract_body(part)
        if result:
            return result

    return None
