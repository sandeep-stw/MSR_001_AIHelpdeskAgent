# Microsoft Reactor session submission

## Title
From Demo to Production: Build an AI Helpdesk Agent with Copilot Studio, MCP and Agent Evaluations

**Alternative titles**
- Your First Production-Ready Agent: Copilot Studio + MCP + Evaluations
- One Agent, Every Helpdesk Request: Copilot Studio Skills, MCP Tools and Testing

## Short description (for listings, ~50 words)
Build an IT and HR helpdesk agent live in Microsoft Copilot Studio. It answers policy questions, troubleshoots problems, and raises, tracks and updates tickets in a real system through the Model Context Protocol (MCP). Then use agent evaluations to test it before shipping it to Microsoft Teams.

## Full description (~180 words)
Most AI agent demos stop at "it answered a question". Real businesses need more: an agent that follows company process, works with the systems they already run, and can be proven correct before it reaches employees.

In this session we build Contoso Helpdesk, a single agent that is the front door for IT and HR requests, live in Microsoft Copilot Studio:

- **Knowledge:** ground answers in company policy documents and cite the source.
- **Skills:** package repeatable processes, such as IT troubleshooting, HR requests and access resets, so every employee gets the same handling.
- **MCP tools:** connect the agent to a ticketing system through a small Python MCP server, so it can create, look up and update tickets.
- **Evaluations:** run a test set, find a wrong answer, fix the instructions and re-run to prove the fix.
- **Ship:** publish the agent to Microsoft Teams.

You'll leave with the demo kit, including the MCP server code, policy documents, agent instructions and test set, so you can rebuild it in your own tenant.

## Level
Intermediate (200)

## Audience
Makers, Power Platform and M365 developers, IT pros and solution architects who want to move Copilot Studio agents from prototype to production.

## Key takeaways
1. How to structure one agent with skills, so it handles several kinds of request without separate agents.
2. How to connect Copilot Studio to any backend system with an MCP server in about 50 lines of Python.
3. How to use agent evaluations to catch wrong answers and prove a fix before you ship.
4. A pattern you can reuse for Facilities, Finance or customer support helpdesks.

## Prerequisites
Basic familiarity with Copilot Studio is helpful but not required. Attendees who want to follow along need a Copilot Studio trial or licence and Python 3.10+.

## Format and length
60 minutes: about 10 minutes of slides and 45 minutes of live demo, plus Q&A.

## Products and technologies
Microsoft Copilot Studio, Model Context Protocol (MCP), Microsoft Dev Tunnels, Microsoft Teams, Python
