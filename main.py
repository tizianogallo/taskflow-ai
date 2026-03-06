"""
TaskFlow AI — AI-Powered Daily Productivity Automation Tool
============================================================
Pulls your Gmail + Google Calendar data and uses Claude AI
to generate a prioritized, actionable daily plan.

Usage:
    python main.py               # Run full plan (last 24h emails, next 48h events)
    python main.py --save        # Also save a Markdown digest
    python main.py --hours 48    # Look back 48 hours for emails
    python main.py --demo        # Run with sample data (no credentials needed)
"""

import argparse
import os
import sys

from dotenv import load_dotenv
from rich.console import Console

from integrations.gmail import fetch_recent_emails, get_google_credentials
from integrations.gcal import fetch_upcoming_events
from agents.planner_agent import generate_daily_plan
from utils.formatter import print_plan, save_markdown_digest
from utils.demo_data import DEMO_EMAILS, DEMO_EVENTS

load_dotenv()
console = Console()


def check_env() -> None:
    """Validate required environment variables are set."""
    missing = []
    if not os.getenv("ANTHROPIC_API_KEY"):
        missing.append("ANTHROPIC_API_KEY")
    if missing:
        console.print(f"[bold red]❌ Missing environment variables: {', '.join(missing)}[/bold red]")
        console.print("[dim]Copy .env.example to .env and fill in your values.[/dim]")
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="TaskFlow AI — Generate your AI-powered daily productivity plan."
    )
    parser.add_argument("--save", action="store_true", help="Save digest as a Markdown file")
    parser.add_argument("--hours", type=int, default=24, help="Hours back to scan emails (default: 24)")
    parser.add_argument("--demo", action="store_true", help="Run with demo data (no Google credentials needed)")
    args = parser.parse_args()

    check_env()

    if args.demo:
        console.print("\n[bold yellow]🎭 Running in DEMO mode with sample data...[/bold yellow]\n")
        emails = DEMO_EMAILS
        events = DEMO_EVENTS
    else:
        console.print("\n[bold cyan]🔄 Fetching your Gmail & Calendar data...[/bold cyan]")

        try:
            creds = get_google_credentials()
            with console.status("[cyan]Reading emails...[/cyan]"):
                emails = fetch_recent_emails(creds, hours_back=args.hours)
            console.print(f"  [green]✓[/green] Fetched {len(emails)} recent emails")

            with console.status("[cyan]Reading calendar...[/cyan]"):
                events = fetch_upcoming_events(creds)
            console.print(f"  [green]✓[/green] Fetched {len(events)} upcoming events\n")

        except FileNotFoundError:
            console.print("[bold red]❌ credentials.json not found.[/bold red]")
            console.print("[dim]Download it from Google Cloud Console and place it in the project root.[/dim]")
            sys.exit(1)

    with console.status("[cyan]🤖 Claude is analyzing your day...[/cyan]"):
        plan = generate_daily_plan(emails, events)

    print_plan(plan, emails, events)

    if args.save:
        path = save_markdown_digest(plan, emails, events)
        console.print(f"[bold green]💾 Digest saved to:[/bold green] {path}\n")


if __name__ == "__main__":
    main()
