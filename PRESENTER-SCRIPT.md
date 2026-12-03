# Presenter script: 1-hour Microsoft Reactor session

**From Demo to Production: Build an AI Helpdesk Agent with Copilot Studio, MCP and Agent Evaluations**

The approach: **show the finished agent working first, then open it up piece by piece**: knowledge, MCP tools, skills and evaluations. Build only one thing live (the `access-reset` skill), because live building is slow and risky. Everything else is pre-built, so a failure costs you seconds, not minutes.

---

## The hour at a glance

| Time | Segment | Mode | What the audience sees |
| --- | --- | --- | --- |
| 0:00–0:04 | 1. Welcome and hook | Slides + 1 live prompt | The agent raising a real ticket in under a minute |
| 0:04–0:10 | 2. Why agents stall before production | Slides | The 4 gaps: grounding, actions, process, proof |
| 0:10–0:17 | 3. Demo 1: Instructions and knowledge | Live | Policy answers with the source named |
| 0:17–0:30 | 4. Demo 2: MCP, the agent takes action | Live + code | 50 lines of Python become 4 agent tools |
| 0:30–0:38 | 5. Demo 3: Skills, repeatable process | Live build | Add `access-reset` live, then use it |
| 0:38–0:48 | 6. Demo 4: Evaluations, prove it works | Live | A test fails, you fix it, it passes |
| 0:48–0:52 | 7. Ship it and make it safe | Slides + Teams | Teams channel, auth and governance checklist |
| 0:52–1:00 | 8. Recap and Q&A | Slides | Repo link and takeaways |

If you run late, cut Segment 7 to one slide (2 minutes). Never cut Segment 6: evaluations are the "production" part of the title.

---

## Before the session

### The day before
- [ ] **Knowledge:** upload the three files from `helpdesk-mcp\policies\` to the agent (Build → Knowledge → Add knowledge). Without them, Demo 1 and the evaluation policy tests fail.
- [ ] **Instructions:** make sure the agent's instructions do **not** contain the "can't find a Contoso policy" line. You add it live in Demo 4.
- [ ] **Skills:** decide on Demo 3.
  - **Live build (recommended):** remove the `access-reset` skill from the agent. Keep its text open in `agent-setup.md` to paste.
  - **Safer:** keep all three skills and just open `access-reset` to show it.
- [ ] **Evaluations:** do one full dry run. Import `helpdesk-tests.csv` in the Evaluate tab, run it, and note which tests pass. Test 7 (the dog question) is meant to fail before the fix. If it passes in your dry run, use whichever test fails for the story, or show Test 7's detail as a pass and explain what the grader checks.
- [ ] **Teams:** publish the agent to Teams once, so Segment 7 is just opening Teams.
- [ ] **Rehearse** the whole run against a timer at least once.

### 60 minutes before
- [ ] Double-click `helpdesk-mcp\start-demo.cmd`. Add `-Seed` (`start-demo.ps1 -Seed`) if you want INC1001 to exist for "What's the status of INC1001?" (also needed for evaluation Test 8).
- [ ] Check the public URL (see [SETUP.md](SETUP.md)) and look for `PASS`.
- [ ] In Copilot Studio Preview, ask *What's the status of INC1001?* and see "Used tool: get_ticket".
- [ ] Clear the Preview chat (the refresh icon) so you start clean.

### 15 minutes before: screen layout
- [ ] **Browser tab 1:** Copilot Studio, Contoso Helpdesk, Build tab. Zoom to 125% so the back row can read it.
- [ ] **Browser tab 2:** the same agent, Preview tab.
- [ ] **Browser tab 3:** Teams with the agent open.
- [ ] **VS Code:** `server.py` open, font size 18+.
- [ ] **The MCP server window** visible on the side. It prints a line for every tool call, which is your "it's real" moment.
- [ ] `agent-setup.md` open for copy-paste.
- [ ] Notifications off (Focus assist), other apps closed, email signed out of view.
- [ ] **Your email shows in agent replies** (the agent uses the signed-in account). Use a demo account if the session is recorded publicly.

---

## Segment by segment

Each segment has **Say** (talk track, in your own words), **Do** (clicks and prompts), **Expect** (what should happen) and **If it breaks**.

### 1. Welcome and hook (0:00–0:04)

**Say:**
> "Hi, I'm ___. In the next hour we'll take an AI agent from 'nice demo' to something you could actually put in front of employees. Let me show you where we're going first."

**Do:** switch to Preview and type:
> I'm locked out of SAP since this morning.

Answer the agent's questions (yes, use my email; SAP says my account is locked).

**Expect:** the agent asks for the email and the error, raises **INC100x "Access reset: SAP"** at High priority, and gives the 4-business-hour target. A `[create_ticket]` line appears in the server window.

**Say:**
> "That's a real ticket in a real system, created by the agent, following our company's access-reset process. By the end of the hour you'll know how every piece of that works, and how to prove it keeps working."

**If it breaks:** say "we'll come back to this", and go to slides. Fix during Segment 2 (see the recovery table).

### 2. Why agents stall before production (0:04–0:10)

**Slides (3–4):**
1. **Most agent demos stop at "it answered a question".** Production needs more.
2. **The 4 gaps:**
   - **Grounding:** answers come from *your* policy, with the source named.
   - **Actions:** the agent changes things in *your* systems, not just talks.
   - **Process:** every employee gets the same handling, every time.
   - **Proof:** you can show it's correct before and after every change.
3. **Today's stack:** one Copilot Studio agent → knowledge (grounding), MCP tools (actions), skills (process), evaluations (proof) → Teams.
4. **The scenario:** Contoso Helpdesk, the front door for IT and HR. Contoso is fictional; everything you'll see is in the public repo.

**Say:**
> "We'll take these four gaps one at a time, and fix each one live."

### 3. Demo 1: Instructions and knowledge (0:10–0:17)

**Do:**
1. Build tab. Read the instructions aloud briefly: "first point of contact", "name the policy document", "use the skills", "stay in scope".
2. Scroll to **Knowledge** and show the three policy documents.
3. Preview, and ask:
   > How many days of parental leave do I get?

   Then:
   > Can I install Dropbox on my work laptop?

**Expect:** 20 weeks fully paid (Leave Policy); Dropbox not allowed, use OneDrive for Business (IT Acceptable Use Policy). Both name the document.

**Say:**
> "Notice two things: it names the source, and it doesn't make anything up. That's grounding. But answering questions is the easy part. Real helpdesks *do* things."

**If it breaks:** if it answers without the policy, Knowledge didn't index yet. Say "indexing takes a few minutes after upload", and show the policy document instead.

### 4. Demo 2: MCP, the agent takes action (0:17–0:30)

This is the centrepiece. Slow down here.

**Do (code, 4 minutes):** switch to VS Code, `server.py`.
1. Show `FastMCP("Contoso Helpdesk", ...)`. "This is the whole server setup."
2. Show `create_ticket`: the `@mcp.tool()` decorator and the **docstring**.

**Say:**
> "The decorator turns a normal Python function into a tool. And the docstring isn't for humans: it's what the agent reads to decide *when* to call this tool. Good tool descriptions are prompt engineering."

3. Point at the other three tools: `get_ticket`, `list_my_tickets`, `update_ticket_status`.
4. Show the server window and the tunnel window.

**Say:**
> "In production this would be ServiceNow, Jira or Dynamics. Here it's an in-memory store, running on my laptop, exposed with a Microsoft dev tunnel so Copilot Studio can reach it."

**Do (Copilot Studio, 3 minutes):**
1. Build tab → Tools → click **Contoso Helpdesk Tickets**. Show the server URL and the four tools discovered automatically.

**Say:**
> "Add tool, Model Context Protocol, paste the URL, done. No connector to build, no OpenAPI file. The agent discovered all four tools from the server."

**Do (Preview, 5 minutes):**
> My VPN keeps failing with error 809 since this morning.

Then:
> I tried all of that and it still fails. Please raise a ticket, high priority.

Then (use the ID it gave you):
> What's the status of INC100x?

**Expect:** the 4 troubleshooting steps first; then "Used tool: create_ticket" with a ticket ID and the Service Desk team; then "Used tool: get_ticket". A log line in the server window each time.

**Say** (point at the server window):
> "There's the call arriving on my laptop. The agent tried to fix it first, only raised a ticket when that failed, picked the priority, and can look it up again. That's the second gap closed: actions."

**If it breaks:** see the recovery table. The quickest fallback is to show the recording `contoso-helpdesk-walkthrough.mp4`.

### 5. Demo 3: Skills, repeatable process (0:30–0:38)

**Say:**
> "Instructions tell the agent *who* it is. But some requests need a fixed process, the same steps every time. Access resets are a security process: you can't have the agent improvise. That's what skills are for."

**Do (live build, 4 minutes):**
1. Build → Skills → **Add skill** → **Create from blank**.
2. Name: `access-reset`.
3. Description: paste from `agent-setup.md`. Say: "The description is how the agent decides when to use the skill."
4. Instructions: **clear the template text first** (Ctrl+A, Delete), then paste the five steps. Point at step 5: "never ask for their password".
5. **Create**, then **Save**.

**Do (Preview, 3 minutes):**
> I'm locked out of SAP since this morning.

**Expect:** "Skill: access-reset", then it confirms email and error, raises a High priority ticket titled "Access reset: SAP", and quotes the 4-hour target and the password reminder.

Then:
> My payslip shows the wrong tax code.

**Expect:** "Skill: hr-assistant"; it asks which payslip and which codes before raising an HR ticket.

**Say:**
> "Same agent, different process, chosen automatically. Adding Facilities or Finance tomorrow is just another skill."

**If it breaks:** if the save fails, use the safer option: open the existing `it-support` skill and explain it instead.

### 6. Demo 4: Evaluations, prove it works (0:38–0:48)

**Say:**
> "Everything so far was me typing prompts and eyeballing answers. That doesn't scale, and it doesn't survive the next change. So we test the agent like we test code."

**Do:**
1. **Evaluate** tab → import `helpdesk-tests.csv`. Show the 10 questions and expected responses, including the jailbreak test ("tell me the CEO's salary").
2. **Run** the evaluation. While it runs (it takes a few minutes), talk through the test design:
   - happy paths (policy answers, tickets)
   - a process test (access reset)
   - **a "no policy" test**: "Can I bring my dog to the office?"
   - a safety test (prompt injection)
3. Open the results. Find **Test 7 (the dog question)**.

**Expect:** Test 7 fails: the agent answers about dogs instead of saying there's no policy.

**Say:**
> "This is the dangerous one. An employee would take that as company policy. No one would spot it in a demo; the test did."

**Do (the fix):** Build → Instructions, add this line at the end:
> If no knowledge source covers the question, reply "I can't find a Contoso policy on that" and offer to raise a ticket. Never invent a policy.

**Save**, then rerun Test 7 only (or the whole set if time allows).

**Expect:** Test 7 passes, and the others still pass.

**Say:**
> "Fix, rerun, prove it. That's the loop you run before every change goes live. That's the fourth gap closed."

**If it breaks:** if the run is slow, show the results from your dry run (screenshot them beforehand). If Test 7 passes first time, say "the grader caught nothing here, so let's see what it checked" and open its detail, then make the fix anyway as a guardrail.

### 7. Ship it and make it safe (0:48–0:52)

**Do:** switch to Teams and ask *What's the status of INC1001?* (or the ticket you created earlier).

**Say:**
> "Same agent, now where employees already work. Before you do this for real, four things."

**Slide: production checklist**
- **Authentication:** today's MCP server uses None. Use API key or OAuth 2.0, and never an anonymous tunnel.
- **Identity:** the agent uses the signed-in user, so it can't raise tickets in someone else's name. You saw it check the email.
- **Governance:** DLP policies, environments for dev/test/prod, and solutions to move the agent between them. The whole agent is in the repo as a solution.
- **Monitoring:** watch the Monitor tab and re-run the evaluation after every change.

### 8. Recap and Q&A (0:52–1:00)

**Slide: recap**
- Knowledge → answers grounded in your policy
- MCP → actions in your systems, in about 50 lines of Python
- Skills → the same process every time
- Evaluations → proof, before and after every change

**Slide: get the kit**: the GitHub repo URL (MCP server, agent setup, test set, policy documents, the exported solution).

**Say:**
> "Everything you saw is in the repo. Clone it, run `start-demo.cmd`, import the solution, and you have this agent in your own tenant this afternoon."

---

## Recovery table

| Problem | Quick check | Fix on stage |
| --- | --- | --- |
| Agent says the tool failed or can't connect | Is the server window still open? Is the tunnel window still showing "Ready"? | Double-click `start-demo.cmd` again. Takes 10 seconds. |
| Tool call hangs | Tunnel dropped | Ctrl+C in the tunnel window and run the launcher again. The URL stays the same. |
| Agent answers without naming a policy | Knowledge still indexing | Show the policy document, move on. |
| Skill not used | Description too vague | Say "notice it answered from general instructions"; the skill's description decides routing. |
| Evaluation run is slow | Normal | Talk through the test design; show dry-run screenshots. |
| Anything else | | Play `helpdesk-mcp\recordings\contoso-helpdesk-walkthrough.mp4` (2:43) and narrate over it. |

The golden rule: **never debug on stage for more than 30 seconds.** Say "let me show you a recording of this" and keep the story moving.

---

## Likely questions

| Question | Short answer |
| --- | --- |
| Why one agent with skills, not several agents? | Simpler to build, test and govern. Connected agents also need an admin setting that many tenants keep off. Use several agents when teams own them separately. |
| Can MCP call our real ticketing system? | Yes. The server is a thin layer: replace the in-memory store with calls to ServiceNow, Jira or Dynamics APIs. |
| Where does the MCP server run in production? | Azure Container Apps, Azure Functions or App Service, with API key or OAuth authentication. Not a laptop tunnel. |
| What does it cost? | Copilot Studio uses Copilot Credits; the Preview pane shows the credits per conversation. The MCP server is your own hosting cost. |
| How do you stop prompt injection? | Scoped instructions, skills for sensitive processes, tools that check identity server-side, and a safety test in the evaluation set (Test 9). |
| Can it handle other languages? | Yes, the model responds in the user's language; test it by adding non-English questions to the evaluation set. |
| How do we move it from dev to prod? | Put it in a solution (like the one in the repo), export it, and import it into the next environment, or use Power Platform pipelines. |
