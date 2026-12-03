# Starting the Contoso Helpdesk demo

The agent in Copilot Studio calls the MCP server on your laptop through a **dev tunnel**. Two things must be running during the demo:

| What | Where it runs | If it stops |
| --- | --- | --- |
| MCP server (`server.py`) | A python window on your laptop, port 8000 | The agent says the tool failed or can't reach the server |
| Dev tunnel host | A PowerShell window | Same: Copilot Studio can't reach your laptop |

## One-time setup (already done on the demo laptop)

```powershell
# 1. Python packages (Python 3.10 or later)
pip install -r "D:\Projects\Microsoft Reactor Demo\01 - Demo\helpdesk-mcp\requirements.txt"

# 2. Dev tunnels CLI
winget install Microsoft.devtunnel

# 3. Sign in and create a persistent tunnel with anonymous access on port 8000
devtunnel user login
devtunnel create contoso-helpdesk -a
devtunnel port create contoso-helpdesk -p 8000
```

If `devtunnel` is "not recognized" after installing, open a new PowerShell window, or use the full path:
`& "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Microsoft.devtunnel_Microsoft.Winget.Source_8wekyb3d8bbwe\devtunnel.exe"`.

## Before every demo

**1. Start the server and the tunnel.** Either double-click `helpdesk-mcp\start-demo.cmd` in File Explorer, or run this in PowerShell (works from any folder):

```powershell
powershell -ExecutionPolicy Bypass -File "D:\Projects\Microsoft Reactor Demo\01 - Demo\helpdesk-mcp\start-demo.ps1"
```

`-ExecutionPolicy Bypass` is needed because Windows blocks `.ps1` scripts by default. It applies to this one run only.

It:
1. opens a new window running the MCP server (leave it open)
2. checks the server and prints `PASS: server reachable and all 4 tools listed`
3. hosts the tunnel in the same window and prints `Ready to accept connections for tunnel: contoso-helpdesk`

Leave both windows open for the whole session.

Use `-Seed` to pre-create ticket INC1001 (useful for the evaluation run and "What's the status of INC1001?"). Without it, the first ticket the agent raises is INC1001.

**2. Check the public URL** from a second PowerShell window:

```powershell
python "D:\Projects\Microsoft Reactor Demo\01 - Demo\helpdesk-mcp\check-server.py" https://<tunnel>-8000.<region>.devtunnels.ms/mcp/
```

You should see `PASS`. The URL is the `Connect via browser` address the tunnel prints, with `/mcp/` added. Keep the trailing slash.

**3. Test in Copilot Studio.** Open the Contoso Helpdesk agent → Preview → ask *What's the status of INC1001?* The reply should show "Used tool: get_ticket".

## Resetting between rehearsals

Tickets are kept in memory only. Close the server window and run the start script again to start back at INC1001. The tunnel keeps running.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| `.\start-demo.ps1` is not recognized | You're in the wrong folder. Use the full path shown above. |
| `running scripts is disabled on this system` | Use `start-demo.cmd`, or the `powershell -ExecutionPolicy Bypass -File ...` command above. |
| `ModuleNotFoundError: No module named 'mcp'` | `pip install -r requirements.txt` (one-time setup step 1). |
| `Port 8000 is already in use` | The server is already running, or another app uses the port. Find it with `Get-NetTCPConnection -LocalPort 8000`. |
| Server check fails | Look at the server window for the Python error. |
| Tunnel says `Unauthorized` or asks you to log in | `devtunnel user login`, then run the start script again. |
| Tunnel not found or expired | Persistent tunnels expire after 30 days unused. Check with `devtunnel show contoso-helpdesk`. If you recreate it, the URL changes: update the MCP tool's Server URL in Copilot Studio (Tools → Contoso Helpdesk Tickets). |
| Agent says it can't reach the tool | Run the public URL check (step 2). If it fails, the server or the tunnel window was closed. |

## After the demo

Close the server window and press Ctrl+C in the tunnel window. Anyone with the tunnel URL can call the server while it runs (anonymous access), so don't leave it running.
