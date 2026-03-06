# ⚡ TaskFlow AI

> AI-powered daily productivity automation — turns your Gmail & Google Calendar into a prioritized action plan.

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Claude AI](https://img.shields.io/badge/Claude-AI%20Powered-orange?logo=anthropic)
![License](https://img.shields.io/badge/License-MIT-green)

---

## What It Does

TaskFlow AI is a command-line productivity tool that automates your daily planning by:

1. **Scanning your Gmail** — reads recent emails, strips noise (promotions/social)
2. **Pulling your Calendar** — fetches upcoming meetings and deadlines
3. **Asking Claude AI** — analyzes everything and generates a structured, prioritized plan
4. **Outputting a digest** — beautifully formatted in the terminal, optionally saved as Markdown

```
⚡ TaskFlow AI — Wednesday, January 15 2025 — 09:00 AM

┌─ 📋 Today's Overview ──────────────────────────────────────────┐
│ You have a high-stakes stakeholder review at 2pm, a P1 client  │
│ escalation that needs same-day resolution, and a budget        │
│ approval expiring at 5pm. Focus the morning on unblocking.     │
└────────────────────────────────────────────────────────────────┘

🎯 Top Priorities

  #  Task                              Why it matters            Urgency
  ─────────────────────────────────────────────────────────────────────
  1  Approve $12,400 license renewal   Expires 5pm — team loses  🔴 HIGH
                                       pipeline access Monday
  2  Fix Acme Corp webhook (P1)        Client call at 1pm, need  🔴 HIGH
                                       fix before 2pm review
  ...

📧 5 emails scanned   📅 5 upcoming events   Powered by Claude AI
```

---

## Features

- 🤖 **AI-powered** — Claude analyzes context, urgency, and dependencies
- 📧 **Gmail integration** — reads recent inbox (excludes spam/promotions)
- 📅 **Calendar integration** — syncs across all your Google calendars
- 🎨 **Rich terminal UI** — color-coded urgency, clean tables
- 💾 **Markdown export** — saves digests with `--save` flag
- 🎭 **Demo mode** — try it instantly without any credentials

---

## Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/yourusername/taskflow-ai.git
cd taskflow-ai
pip install -r requirements.txt
```

### 2. Configure

```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 3. Try Demo Mode (no credentials needed)

```bash
python main.py --demo
```

### 4. Full Setup (Gmail + Calendar)

**Get Google credentials:**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a project → Enable **Gmail API** and **Google Calendar API**
3. Create OAuth 2.0 credentials → Download as `credentials.json`
4. Place `credentials.json` in the project root

**Run:**
```bash
python main.py           # Default: last 24h emails, next 48h events
python main.py --save    # Also save a Markdown digest file
python main.py --hours 48  # Scan last 48h of emails
```

---

## Project Structure

```
taskflow-ai/
├── main.py                   # CLI entry point
├── integrations/
│   ├── gmail.py              # Gmail API integration
│   └── gcal.py               # Google Calendar API integration
├── agents/
│   └── planner_agent.py      # Claude AI planning logic
├── utils/
│   ├── formatter.py          # Rich terminal + Markdown output
│   └── demo_data.py          # Sample data for demo mode
├── digests/                  # Auto-created: saved Markdown plans
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## Extending TaskFlow AI

Some ideas for expanding the project:

| Feature | Description |
|---|---|
| **Slack notifications** | Post daily digest to a Slack channel |
| **Notion sync** | Write priorities to a Notion database |
| **Email drafting** | Auto-draft replies for flagged emails |
| **Cron scheduling** | Run automatically each morning via cron/Task Scheduler |
| **Web dashboard** | Add a FastAPI + React frontend |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| [Anthropic Claude](https://anthropic.com) | AI planning & prioritization |
| [Google APIs](https://developers.google.com) | Gmail & Calendar data |
| [Rich](https://github.com/Textualize/rich) | Terminal UI |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Environment config |

---

## License

MIT — free to use, modify, and build upon.

---

*Built to demonstrate real-world AI automation for productivity workflows.*
