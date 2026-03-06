"""
Google Calendar integration — fetches upcoming events.
"""

from datetime import datetime, timedelta, timezone

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


def fetch_upcoming_events(creds: Credentials, hours_ahead: int = 48, max_results: int = 20) -> list[dict]:
    """
    Fetch upcoming calendar events within the next `hours_ahead` hours.

    Returns a list of dicts with keys: title, start, end, location, description, calendar.
    """
    service = build("calendar", "v3", credentials=creds)

    now = datetime.now(timezone.utc)
    time_max = now + timedelta(hours=hours_ahead)

    calendar_list = service.calendarList().list().execute()
    calendars = calendar_list.get("items", [])

    all_events = []

    for cal in calendars:
        if cal.get("accessRole") not in ("owner", "writer", "reader"):
            continue

        events_result = service.events().list(
            calendarId=cal["id"],
            timeMin=now.isoformat(),
            timeMax=time_max.isoformat(),
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime",
        ).execute()

        for event in events_result.get("items", []):
            start = event["start"].get("dateTime", event["start"].get("date", ""))
            end = event["end"].get("dateTime", event["end"].get("date", ""))

            all_events.append({
                "title": event.get("summary", "(No title)"),
                "start": start,
                "end": end,
                "location": event.get("location", ""),
                "description": (event.get("description", "") or "")[:300],
                "calendar": cal.get("summary", "Unknown"),
                "attendees": len(event.get("attendees", [])),
            })

    # Sort by start time
    all_events.sort(key=lambda e: e["start"])
    return all_events


def format_event_time(iso_time: str) -> str:
    """Convert ISO datetime string to a human-readable format."""
    try:
        dt = datetime.fromisoformat(iso_time)
        return dt.strftime("%a %b %d, %I:%M %p")
    except ValueError:
        return iso_time  # Date-only events
