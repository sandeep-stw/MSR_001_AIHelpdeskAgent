<#
Starts the Contoso Helpdesk demo: MCP server in its own window, then the dev tunnel in this one.

  .\start-demo.ps1            # clean server (live Demo 2 creates INC1001)
  .\start-demo.ps1 -Seed      # pre-creates INC1001 (backup agents, evaluation runs)

First time only:
  winget install Microsoft.devtunnel
  devtunnel user login
  devtunnel create contoso-helpdesk -a      # persistent tunnel, anonymous access
  devtunnel port create contoso-helpdesk -p 8000
#>
param(
    [switch]$Seed,
    [string]$TunnelId = "contoso-helpdesk"
)

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$serverArgs = @("server.py")
if ($Seed) { $serverArgs += "--seed" }

Write-Host "Starting MCP server on http://localhost:8000/mcp ..." -ForegroundColor Cyan
Start-Process -FilePath "python" -ArgumentList $serverArgs -WorkingDirectory $here

Start-Sleep -Seconds 4
python (Join-Path $here "check-server.py")
if ($LASTEXITCODE -ne 0) { Write-Host "Server check failed - see the server window." -ForegroundColor Red; exit 1 }

if (-not (Get-Command devtunnel -ErrorAction SilentlyContinue)) {
    Write-Host "devtunnel CLI not found. Install it with: winget install Microsoft.devtunnel" -ForegroundColor Yellow
    exit 1
}

Write-Host "Hosting dev tunnel '$TunnelId'. Copy the https URL for port 8000 and add /mcp." -ForegroundColor Cyan
Write-Host "Then, in another terminal: python check-server.py https://<tunnel-url>/mcp" -ForegroundColor Cyan
devtunnel host $TunnelId
