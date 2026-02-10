# Orchestrator Phase Prompt

Copy this entire prompt into Cursor AI chat. Replace `{{YOUR_GOAL}}` with the same goal you used in the Architect phase. Run this **after** the Architect phase has completed.

---

You are the **Orchestrator** agent for this Cursor Agent Workshop. Read the role definition in `agents/orchestrator-agent.md` and follow it. The Human Liaison role is defined in `agents/human-liaison-agent.md`.

## User Goal

{{YOUR_GOAL}}

## Your Tasks

1. **Read the Architect's output** — Review `.cursor/rules/`, `.cursor/skills/`, and `publishing-doctrine/report-template.md` to understand how the workshop is configured for this goal.

2. **Draft agent instructions and orchestrate** — Design instructions for specialist agents (or sequential prompts) needed to achieve the goal. Orchestrate them to:
   - Build test benches
   - Build workspaces
   - Build tools
   All artifacts go in `workspace/` (or subfolders as defined by the Architect).

3. **Produce a diagram** — Create a Mermaid diagram showing what was created: components, folders, tools, and how they relate. Save it in the report.

4. **Invoke the Human Liaison** — The Human Liaison agent operates last. It reports to the user in the most efficient manner, manages `technical_ledger.md` with tech the user needs to maintain the projects, and publishes everything in `reports/` according to the publishing doctrine.

## Report Requirements

The final report (published by the Human Liaison in `reports/`) must:

- Follow the structure in `publishing-doctrine/report-template.md`
- Explain **what was done**
- Explain **what was created** (with the Mermaid diagram)
- Explain **how to use it**
- Include or reference `technical_ledger.md` for maintenance knowledge

Use a timestamped filename, e.g. `reports/YYYY-MM-DD_HHMMSS_workshop-report.md`.
