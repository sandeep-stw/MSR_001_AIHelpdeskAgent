# AI Helpdesk Agent: Copilot Studio + MCP + Agent Evaluations

Demo kit for the Microsoft Reactor session **"From Demo to Production: Build an AI Helpdesk Agent with Copilot Studio, MCP and Agent Evaluations"**.

Contoso Helpdesk is one Copilot Studio agent that answers IT and HR questions, uses **skills** for repeatable processes (IT support, HR requests, access resets), and creates, looks up and updates tickets through an **MCP server**.

Contoso is a fictional company. The policy documents and tickets are made up for the demo.

## What's here

| Path | What it is |
| --- | --- |
| [reactor-session-submission.md](reactor-session-submission.md) | Session title, abstract, level, audience and takeaways |
| [helpdesk-mcp/server.py](helpdesk-mcp/server.py) | Python MCP server (FastMCP, streamable HTTP) with 4 tools: `create_ticket`, `get_ticket`, `list_my_tickets`, `update_ticket_status` |
| [helpdesk-mcp/check-server.py](helpdesk-mcp/check-server.py) | Read-only smoke test for the server, locally or through the tunnel |
| [helpdesk-mcp/start-demo.ps1](helpdesk-mcp/start-demo.ps1) | Starts the server and the dev tunnel |
| [helpdesk-mcp/agent-setup.md](helpdesk-mcp/agent-setup.md) | Copy-paste text for the agent: instructions, skills, MCP tool fields, demo prompts |
| [helpdesk-mcp/helpdesk-tests.csv](helpdesk-mcp/helpdesk-tests.csv) | 10-question evaluation test set for Copilot Studio |
| [helpdesk-mcp/policies/](helpdesk-mcp/policies/) | Three fictional policy documents to upload as knowledge |

**Starting the demo on the day:** see [SETUP.md](SETUP.md). **Running the hour:** see [PRESENTER-SCRIPT.md](PRESENTER-SCRIPT.md).

## Run the MCP server

```powershell
cd helpdesk-mcp
pip install -r requirements.txt
python server.py            # serves http://localhost:8000/mcp/
python check-server.py      # in a second terminal
```

Copilot Studio needs a public HTTPS URL. Expose the server with Microsoft Dev Tunnels:

```powershell
devtunnel user login
devtunnel create contoso-helpdesk -a
devtunnel port create contoso-helpdesk -p 8000
devtunnel host contoso-helpdesk
```

Use `https://<tunnel>-8000.<region>.devtunnels.ms/mcp/` (with the trailing slash) as the server URL.

## Build the agent in Copilot Studio

1. Create an agent named **Contoso Helpdesk** and paste the instructions from `agent-setup.md` (skills version).
2. Skills → Add skill → Create from blank: add `it-support`, `hr-assistant` and `access-reset`. Clear the template text in each Instructions box before pasting.
3. Tools → Add tool → Add → Model Context Protocol (MCP): name `Contoso Helpdesk Tickets`, the tunnel URL, authentication None. Create a connection and add it.
4. Knowledge → upload the three files from `policies/`.
5. Evaluate → import `helpdesk-tests.csv` and run.

## Or import the solution

[solution/](solution/) has the agent exported from Copilot Studio as a Power Platform solution:

- `ContosoHelpdesk_1_0_0_0.zip`: unmanaged solution, ready to import
- `src/`: the same solution unpacked with `pac solution unpack`, so changes are readable in Git

It contains the agent, its three skills, the MCP tool, the **Contoso Helpdesk Tickets** custom connector and a connection reference. Knowledge files are not included; upload them after import.

The connector's host is a placeholder (`your-tunnel-8000.your-region.devtunnels.ms`). Before importing, either edit `src/Connectors/*_openapidefinition.json` and repack:

```powershell
pac solution pack --zipfile solution\ContosoHelpdesk_1_0_0_0.zip --folder solution\src --packagetype Unmanaged
```

or import as is and change the host afterwards in Power Apps → Custom connectors → Contoso Helpdesk Tickets. Then import in Power Apps → Solutions → Import solution, create the connection when asked, and open the agent in Copilot Studio.

Authentication None is for the demo only. Use API key or OAuth 2.0 for anything real.
