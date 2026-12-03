@echo off
rem Double-click to start the Contoso Helpdesk demo (MCP server + dev tunnel).
rem Add -Seed after the script path below to pre-create ticket INC1001.
powershell -NoProfile -ExecutionPolicy Bypass -NoExit -File "%~dp0start-demo.ps1" %*
