# Cursor Agent Workshop — Start Here

## What Is This?

This is a **Cursor Agent Workshop** — a folder kitted for AI agents that work in Cursor. You define a goal, run two prompts in sequence, and the agents configure the workshop, build workspaces and tools, then report back with a diagram and a report.

**No coding required to start.** You only need to read this file, copy two prompts into Cursor AI, and add your goal.

---

## How It Works

The workshop runs in **two phases**:

1. **Architect Phase** — An Architect agent reads your goal, sets up Cursor rules and skills, defines the report format (publishing doctrine), and optimizes the folder structure.
2. **Orchestrator Phase** — An Orchestrator agent uses those rules and skills to orchestrate agents that build test benches, workspaces, and tools. A Human Liaison agent then reports everything in accordance with the publishing doctrine.

```mermaid
flowchart LR
    subgraph user [User]
        U1[Read STARTHERE]
        U2[Add Goal to Prompt 1]
        U3[Add Goal to Prompt 2]
    end
    
    subgraph phase1 [Architect Phase]
        A1[Run Prompt 1 in Cursor]
        A2[Architect sets rules and skills]
        A3[Architect sets publishing doctrine]
        A4[Architect optimizes structure]
    end
    
    subgraph phase2 [Orchestrator Phase]
        O1[Run Prompt 2 in Cursor]
        O2[Orchestrator builds workspaces]
        O3[Orchestrator builds tools]
        O4[Human Liaison publishes report]
    end
    
    U1 --> A1
    U2 --> A1
    A1 --> A2 --> A3 --> A4
    A4 --> U3
    U3 --> O1
    O1 --> O2 --> O3 --> O4
    O4 --> Report[Diagram and Report]
```

---

## Step-by-Step Instructions

### Step 1: Copy the Architect Prompt

1. Open `prompts/01-architect-prompt.md`
2. Copy the entire contents

### Step 2: Run the Architect Phase

1. Open Cursor AI chat (Ctrl+L or Cmd+L)
2. Paste the prompt
3. Replace `{{YOUR_GOAL}}` with your actual goal (e.g., "Build a Python test bench for API testing")
4. Send the message
5. Wait for the Architect to finish. It will create/update rules, skills, and the publishing doctrine.

### Step 3: Copy the Orchestrator Prompt

1. Open `prompts/02-orchestrator-prompt.md`
2. Copy the entire contents

### Step 4: Run the Orchestrator Phase

1. In the same or a new Cursor chat, paste the Orchestrator prompt
2. Replace `{{YOUR_GOAL}}` with the same goal you used in Step 2
3. Send the message
4. The Orchestrator will build workspaces, test benches, and tools, then the Human Liaison will publish a report in `reports/`

### Step 5: Review the Report

1. Open the `reports/` folder
2. Find the latest report (timestamped filename)
3. Read the diagram and report — it explains what was done, what was created, and how to use it

---

## Folder Structure

```
Cursor-Agent-Workshop-Template/
├── STARTHERE.md              ← You are here
├── prompts/
│   ├── 01-architect-prompt.md
│   └── 02-orchestrator-prompt.md
├── cursor-templates/         ← Architect reads these, writes to .cursor/
│   ├── rules/
│   └── skills/
├── agents/
│   ├── architect-agent.md
│   ├── orchestrator-agent.md
│   └── human-liaison-agent.md
├── publishing-doctrine/
│   └── report-template.md    ← Architect customizes
├── workspace/                ← Orchestrator creates tools here
└── reports/                  ← Diagram + report published here
```

The Architect creates `.cursor/rules/` and `.cursor/skills/` when it runs (these may be hidden in some editors).

---

## Learning More

Want to understand the workshop in depth? Use the **educational workshop** in `../Cursor-Agent-Workshop-Edu/` — Jupyter notebooks that walk you through each phase with exercises and visuals.

- **Educational Workshop**: [../Cursor-Agent-Workshop-Edu/README.md](../Cursor-Agent-Workshop-Edu/README.md)

---

## Quick Reference

| Phase      | Prompt File                    | What Happens                                      |
|-----------|---------------------------------|---------------------------------------------------|
| Architect | `prompts/01-architect-prompt.md` | Rules, skills, publishing doctrine, structure     |
| Orchestrator | `prompts/02-orchestrator-prompt.md` | Workspaces, tools, diagram, report in `reports/` |
