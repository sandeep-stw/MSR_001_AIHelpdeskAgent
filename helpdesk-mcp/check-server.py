"""Smoke test for the Contoso Helpdesk MCP server. Read-only: it creates no tickets.

Usage:
    python check-server.py                                   # local server
    python check-server.py https://<tunnel>.devtunnels.ms/mcp  # through the dev tunnel
"""
import asyncio
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

EXPECTED = {"create_ticket", "get_ticket", "list_my_tickets", "update_ticket_status"}


async def main(url: str) -> int:
    print(f"Connecting to {url} ...")
    async with streamablehttp_client(url) as (read, write, _):
        async with ClientSession(read, write) as session:
            info = await session.initialize()
            print(f"  server: {info.serverInfo.name}")
            tools = {t.name for t in (await session.list_tools()).tools}
            print(f"  tools:  {', '.join(sorted(tools))}")
            missing = EXPECTED - tools
            if missing:
                print(f"FAIL: missing tools {sorted(missing)}")
                return 1
            result = await session.call_tool("get_ticket", {"ticket_id": "INC1001"})
            text = result.content[0].text
            seeded = '"ticket_id": "INC1001"' in text
            print(f"  INC1001: {'exists (server was started with --seed or Demo 2 ran)' if seeded else 'not created yet'}")
    print("PASS: server reachable and all 4 tools listed")
    return 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000/mcp"
    sys.exit(asyncio.run(main(target)))
