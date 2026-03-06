"""
Demo data — realistic sample emails and events for showcasing without credentials.
Run with: python main.py --demo
"""

DEMO_EMAILS = [
    {
        "id": "demo_1",
        "subject": "Q3 Product Roadmap Review — Action Required",
        "sender": "Sarah Chen <sarah.chen@company.com>",
        "date": "Today, 8:14 AM",
        "snippet": "Hi, I need your input on three key features before the stakeholder call...",
        "body_preview": "Hi, I need your input on three key features before the 2pm stakeholder call today. "
                        "Please review the attached Figma designs and confirm scope. "
                        "The engineering team is blocked on your sign-off for the API integration spec.",
    },
    {
        "id": "demo_2",
        "subject": "Re: Budget approval needed — expires today",
        "sender": "Finance Team <finance@company.com>",
        "date": "Today, 7:45 AM",
        "snippet": "Reminder: the $12,400 software license renewal request expires at 5pm today...",
        "body_preview": "Reminder: the $12,400 software license renewal request expires at 5pm today. "
                        "Without approval, the team will lose access to our data pipeline tool starting Monday.",
    },
    {
        "id": "demo_3",
        "subject": "New hire onboarding checklist — James starts Monday",
        "sender": "HR Portal <hr@company.com>",
        "date": "Yesterday, 4:30 PM",
        "snippet": "James Rodriguez's onboarding is scheduled for Monday 9am. Please complete manager setup tasks...",
        "body_preview": "James Rodriguez's onboarding is scheduled for Monday 9am. "
                        "Please complete: (1) system access request, (2) 30-60-90 day plan, "
                        "(3) team introduction email. Tasks due by Friday EOD.",
    },
    {
        "id": "demo_4",
        "subject": "Weekly metrics report — traffic down 12%",
        "sender": "Analytics Bot <noreply@analytics.com>",
        "date": "Today, 6:00 AM",
        "snippet": "Weekly summary: Organic traffic -12%, conversions -3%, avg session +18s...",
        "body_preview": "Weekly summary: Organic traffic -12% WoW, conversions -3%, avg session +18s. "
                        "Top drop: blog landing pages. Possible cause: recent CMS migration. "
                        "Recommend immediate SEO audit.",
    },
    {
        "id": "demo_5",
        "subject": "Client escalation: Acme Corp integration broken since deploy",
        "sender": "Support <support@company.com>",
        "date": "Today, 9:02 AM",
        "snippet": "Acme Corp is reporting their webhook integration has been failing since last night's deploy...",
        "body_preview": "Acme Corp is reporting their webhook integration has been failing since last night's deploy. "
                        "They've opened a P1 ticket. Their technical lead Marcus is available for a call today between 1-3pm.",
    },
]

DEMO_EVENTS = [
    {
        "title": "Standup — Engineering Team",
        "start": "2025-01-15T09:30:00-05:00",
        "end": "2025-01-15T09:45:00-05:00",
        "location": "Zoom",
        "description": "Daily engineering standup",
        "calendar": "Work",
        "attendees": 8,
    },
    {
        "title": "Q3 Roadmap Stakeholder Review",
        "start": "2025-01-15T14:00:00-05:00",
        "end": "2025-01-15T15:00:00-05:00",
        "location": "Conference Room B / Zoom",
        "description": "Quarterly roadmap presentation to exec team. Need final slides.",
        "calendar": "Work",
        "attendees": 12,
    },
    {
        "title": "1:1 with Alex (Manager)",
        "start": "2025-01-15T11:00:00-05:00",
        "end": "2025-01-15T11:30:00-05:00",
        "location": "Slack Huddle",
        "description": "Weekly check-in. Discuss Q3 priorities and budget escalation.",
        "calendar": "Work",
        "attendees": 2,
    },
    {
        "title": "Acme Corp — Client Call (P1)",
        "start": "2025-01-15T13:00:00-05:00",
        "end": "2025-01-15T13:30:00-05:00",
        "location": "Google Meet",
        "description": "Investigate webhook failure. Bring engineering lead.",
        "calendar": "Work",
        "attendees": 4,
    },
    {
        "title": "Team lunch — Welcome Maria",
        "start": "2025-01-15T12:00:00-05:00",
        "end": "2025-01-15T13:00:00-05:00",
        "location": "Trattoria Roma, 42 Main St",
        "description": "Welcome lunch for new team member.",
        "calendar": "Work",
        "attendees": 6,
    },
]
