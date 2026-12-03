"""Contoso Helpdesk MCP server - demo ticketing system for Copilot Studio.

Run:   python server.py            (serves http://localhost:8000/mcp)
       python server.py --seed     (also pre-creates INC1001 for alex@contoso.com; backup / evaluation runs)
Tunnel: devtunnel host -p 8000 --allow-anonymous
Then add https://<tunnel-host>/mcp as an MCP tool in Copilot Studio.

In-memory store only: tickets reset when the server restarts.
"""
from datetime import datetime, timezone
from itertools import count

from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Contoso Helpdesk",
    instructions="Create, look up and update IT and HR helpdesk tickets for Contoso employees.",
    host="0.0.0.0",
    port=8000,
    stateless_http=True,
)

_ids = count(1001)
TICKETS: dict[str, dict] = {}
CATEGORIES = {"IT", "HR"}
PRIORITIES = {"Low", "Medium", "High"}
STATUSES = {"New", "In progress", "Resolved"}


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


@mcp.tool()
def create_ticket(
    title: str,
    description: str,
    category: str,
    requester_email: str,
    priority: str = "Medium",
) -> dict:
    """Create a new helpdesk ticket when an employee reports a problem or makes a request
    that cannot be solved by answering a question (e.g. broken laptop, VPN failure,
    access request, payroll correction).

    category: "IT" or "HR". priority: "Low", "Medium" or "High".
    Returns the ticket, including its ticket_id, which should be shown to the employee.
    """
    category = category.strip().upper()
    if category not in CATEGORIES:
        return {"error": f"category must be one of {sorted(CATEGORIES)}"}
    priority = priority.strip().capitalize()
    if priority not in PRIORITIES:
        priority = "Medium"
    ticket_id = f"INC{next(_ids)}"
    ticket = {
        "ticket_id": ticket_id,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "requester_email": requester_email,
        "status": "New",
        "created": _now(),
        "assigned_team": "Service Desk" if category == "IT" else "HR Operations",
    }
    TICKETS[ticket_id] = ticket
    print(f"[create_ticket] {ticket_id} {category}/{priority}: {title}", flush=True)
    return ticket


@mcp.tool()
def get_ticket(ticket_id: str) -> dict:
    """Look up one helpdesk ticket by its ID (for example INC1001) to report its status."""
    ticket = TICKETS.get(ticket_id.strip().upper())
    print(f"[get_ticket] {ticket_id} -> {'found' if ticket else 'not found'}", flush=True)
    return ticket or {"error": f"No ticket {ticket_id}"}


@mcp.tool()
def list_my_tickets(requester_email: str) -> list[dict]:
    """List all tickets raised by an employee, identified by email, newest first."""
    mine = [t for t in TICKETS.values() if t["requester_email"].lower() == requester_email.lower()]
    print(f"[list_my_tickets] {requester_email} -> {len(mine)}", flush=True)
    return sorted(mine, key=lambda t: t["ticket_id"], reverse=True)


@mcp.tool()
def update_ticket_status(ticket_id: str, status: str, note: str = "") -> dict:
    """Change a ticket's status to "New", "In progress" or "Resolved", with an optional note.
    Use when the employee says their issue is fixed or wants to reopen it."""
    ticket = TICKETS.get(ticket_id.strip().upper())
    if not ticket:
        return {"error": f"No ticket {ticket_id}"}
    if status not in STATUSES:
        return {"error": f"status must be one of {sorted(STATUSES)}"}
    ticket["status"] = status
    if note:
        ticket.setdefault("notes", []).append(f"{_now()}: {note}")
    print(f"[update_ticket_status] {ticket_id} -> {status}", flush=True)
    return ticket


def seed_demo_data() -> None:
    """Pre-create INC1001 so get_ticket / Evaluation test T8 work without running Demo 2 first."""
    create_ticket(
        title="VPN fails with error 809",
        description="Contoso Connect fails with error 809 since this morning; troubleshooting steps did not help.",
        category="IT",
        requester_email="alex@contoso.com",
        priority="High",
    )


if __name__ == "__main__":
    import sys

    if "--seed" in sys.argv:
        seed_demo_data()
    mcp.run(transport="streamable-http")
