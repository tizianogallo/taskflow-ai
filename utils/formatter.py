"""
Formatter — renders the daily plan beautifully in the terminal
and optionally saves it as a Markdown digest file.
"""

from datetime import datetime
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.text import Text
from rich.rule import Rule

console = Console()

URGENCY_COLORS = {
    "high": "bold red",
    "medium": "bold yellow",
    "low": "bold green",
}

URGENCY_ICONS = {
    "high": "🔴",
    "medium": "🟡",
    "low": "🟢",
}


def print_plan(plan: dict, emails: list[dict], events: list[dict]) -> None:
    """Render the full daily plan in the terminal."""
    now = datetime.now().strftime("%A, %B %d %Y — %I:%M %p")

    console.print()
    console.print(Rule(f"[bold cyan]⚡ TaskFlow AI — {now}[/bold cyan]"))
    console.print()

    # Summary
    console.print(Panel(
        f"[italic]{plan['summary']}[/italic]",
        title="[bold]📋 Today's Overview[/bold]",
        border_style="cyan",
    ))
    console.print()

    # Top Priorities
    console.print("[bold underline]🎯 Top Priorities[/bold underline]")
    console.print()
    priority_table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
    priority_table.add_column("#", width=3)
    priority_table.add_column("Task", min_width=30)
    priority_table.add_column("Why it matters", min_width=35)
    priority_table.add_column("Urgency", width=10)

    for i, p in enumerate(plan.get("priorities", []), 1):
        urgency = p.get("urgency", "medium").lower()
        color = URGENCY_COLORS.get(urgency, "white")
        icon = URGENCY_ICONS.get(urgency, "⚪")
        priority_table.add_row(
            str(i),
            p["task"],
            p["reason"],
            Text(f"{icon} {urgency.upper()}", style=color),
        )

    console.print(priority_table)
    console.print()

    # Suggested Schedule
    if plan.get("suggested_schedule"):
        console.print("[bold underline]🗓  Suggested Schedule[/bold underline]")
        console.print()
        for slot in plan["suggested_schedule"]:
            console.print(f"  [bold cyan]{slot['time']:>9}[/bold cyan]  {slot['activity']}")
        console.print()

    # Insights
    if plan.get("insights"):
        console.print("[bold underline]💡 Key Insights[/bold underline]")
        console.print()
        for insight in plan["insights"]:
            console.print(f"  • {insight}")
        console.print()

    # Stats footer
    console.print(Rule())
    console.print(
        f"  [dim]📧 {len(emails)} emails scanned   "
        f"📅 {len(events)} upcoming events   "
        f"Powered by Claude AI[/dim]"
    )
    console.print()


def save_markdown_digest(plan: dict, emails: list[dict], events: list[dict], output_dir: str = "digests") -> str:
    """Save the daily plan as a Markdown file and return the file path."""
    Path(output_dir).mkdir(exist_ok=True)
    now = datetime.now()
    filename = f"{output_dir}/digest_{now.strftime('%Y-%m-%d_%H%M')}.md"

    lines = [
        f"# ⚡ TaskFlow AI Daily Digest",
        f"*Generated: {now.strftime('%A, %B %d %Y at %I:%M %p')}*",
        "",
        "## 📋 Overview",
        plan.get("summary", ""),
        "",
        "## 🎯 Top Priorities",
        "",
    ]

    for i, p in enumerate(plan.get("priorities", []), 1):
        urgency = p.get("urgency", "medium").upper()
        lines.append(f"{i}. **{p['task']}** `[{urgency}]`")
        lines.append(f"   > {p['reason']}")
        lines.append("")

    if plan.get("suggested_schedule"):
        lines += ["## 🗓 Suggested Schedule", ""]
        for slot in plan["suggested_schedule"]:
            lines.append(f"- **{slot['time']}** — {slot['activity']}")
        lines.append("")

    if plan.get("insights"):
        lines += ["## 💡 Key Insights", ""]
        for insight in plan["insights"]:
            lines.append(f"- {insight}")
        lines.append("")

    lines += [
        "---",
        f"*📧 {len(emails)} emails scanned · 📅 {len(events)} upcoming events · Powered by Claude AI*",
    ]

    Path(filename).write_text("\n".join(lines))
    return filename
