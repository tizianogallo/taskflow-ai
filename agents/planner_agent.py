"""
AI Planner Agent — uses Claude to generate a prioritized daily action plan
based on emails and calendar events.
"""

import json
import os

import anthropic


def generate_daily_plan(emails: list[dict], events: list[dict]) -> dict:
    """
    Send emails + calendar data to Claude and get back a structured daily plan.

    Returns a dict with keys:
        - summary: str
        - priorities: list of {task, reason, urgency}
        - insights: list of str
        - suggested_schedule: list of {time, activity}
    """
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    email_text = _format_emails_for_prompt(emails)
    calendar_text = _format_events_for_prompt(events)

    prompt = f"""You are a world-class executive assistant and productivity coach.

Based on the emails and calendar events below, generate a highly actionable daily plan.

---
## RECENT EMAILS ({len(emails)} unread/recent):
{email_text}

---
## UPCOMING CALENDAR EVENTS ({len(events)} events):
{calendar_text}

---
Respond ONLY with a valid JSON object in this exact format (no markdown, no extra text):
{{
  "summary": "2-3 sentence overview of today's priorities and context",
  "priorities": [
    {{
      "task": "Clear action item",
      "reason": "Why this matters",
      "urgency": "high|medium|low"
    }}
  ],
  "insights": [
    "Key observation or pattern noticed across emails/calendar"
  ],
  "suggested_schedule": [
    {{
      "time": "9:00 AM",
      "activity": "What to do and why"
    }}
  ]
}}

Limit priorities to top 5. Limit insights to 3. Limit schedule to 6 slots."""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = response.content[0].text.strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        # Fallback: strip any accidental markdown fences
        clean = raw.replace("```json", "").replace("```", "").strip()
        return json.loads(clean)


def _format_emails_for_prompt(emails: list[dict]) -> str:
    if not emails:
        return "No recent emails."
    lines = []
    for i, e in enumerate(emails[:15], 1):
        lines.append(
            f"{i}. FROM: {e['sender']}\n"
            f"   SUBJECT: {e['subject']}\n"
            f"   PREVIEW: {e['body_preview'][:200]}"
        )
    return "\n\n".join(lines)


def _format_events_for_prompt(events: list[dict]) -> str:
    if not events:
        return "No upcoming events."
    lines = []
    for i, ev in enumerate(events[:20], 1):
        attendee_note = f" ({ev['attendees']} attendees)" if ev["attendees"] > 0 else ""
        location_note = f" @ {ev['location']}" if ev["location"] else ""
        lines.append(
            f"{i}. {ev['title']}{attendee_note}\n"
            f"   When: {ev['start']} → {ev['end']}{location_note}\n"
            f"   Calendar: {ev['calendar']}"
        )
    return "\n\n".join(lines)
