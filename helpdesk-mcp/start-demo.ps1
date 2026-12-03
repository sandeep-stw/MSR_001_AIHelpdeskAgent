<#
Starts the Contoso Helpdesk demo: the MCP server in its own window, a health check, then the dev tunnel in this window.
Run it from any folder:

  & "D:\Projects\Microsoft Reactor Demo\01 - Demo\helpdesk-mcp\start-demo.ps1"           # clean server, first ticket is INC1001
  & "D:\Projects\Microsoft Reactor Demo\01 - Demo\helpdesk-mcp\start-demo.ps1" -Seed     # pre-creates INC1001

Leave this window open during the demo: closing it stops the tunnel. Close the server window to stop the server.

First time only (see SETUP.md):
  pip install -r requirements.txt
  winget install Microsoft.devtunnel
  devtunnel user login
  devtunnel create contoso-helpdesk -a
  devtunnel port create contoso-helpdesk -p 8000
#>
param(
    [switch]$Seed,
    [string]$TunnelId = "contoso-helpdesk"
)

$here = Split-Path -Parent $MyInvocation.MyCommand.Path

# 1. Find devtunnel (winget does not always add it to PATH)
$devtunnel = (Get-Command devtunnel -ErrorAction SilentlyContinue).Source
if (-not $devtunnel) {
    $devtunnel = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Microsoft.devtunnel_*\devtunnel.exe" -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
}
if (-not $devtunnel) {
    Write-Host "devtunnel not found. Install it with: winget install Microsoft.devtunnel" -ForegroundColor Red
    exit 1
}

# 2. Start the MCP server, unless something already listens on port 8000
$listening = Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue
if ($listening) {
    Write-Host "Port 8000 is already in use: assuming the MCP server is running." -ForegroundColor Yellow
} else {
    $serverArgs = @("server.py")
    if ($Seed) { $serverArgs += "--seed" }
    Write-Host "Starting MCP server in a new window (http://localhost:8000/mcp/) ..." -ForegroundColor Cyan
    Start-Process -FilePath "python" -ArgumentList $serverArgs -WorkingDirectory $here
    Start-Sleep -Seconds 5
}

# 3. Check the server locally
python (Join-Path $here "check-server.py") "http://localhost:8000/mcp/"
if ($LASTEXITCODE -ne 0) {
    Write-Host "Server check failed. Look at the server window for the error." -ForegroundColor Red
    exit 1
}

# 4. Host the tunnel, unless it is already being hosted
if (Get-Process devtunnel -ErrorAction SilentlyContinue) {
    Write-Host "A devtunnel host is already running: not starting another." -ForegroundColor Yellow
    Write-Host "Check the public URL with: python check-server.py https://<tunnel>-8000.<region>.devtunnels.ms/mcp/" -ForegroundColor Cyan
    exit 0
}
Write-Host "Hosting dev tunnel '$TunnelId'. Keep this window open. Copilot Studio URL: https://<tunnel>-8000.<region>.devtunnels.ms/mcp/" -ForegroundColor Cyan
& $devtunnel host $TunnelId
