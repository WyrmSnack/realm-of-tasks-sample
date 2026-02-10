# Workshop Report Template

The Architect customizes this template for the user's goal. The Orchestrator and Human Liaison must follow this structure when publishing reports.

---

## Report Structure

Every report published in `reports/` must include these sections:

### 1. Executive Summary

One paragraph: what was accomplished and the main deliverables.

### 2. What Was Done

Bulleted list of actions taken:

- Action 1
- Action 2
- Action 3

### 3. What Was Created

List of artifacts with paths. Include a Mermaid diagram showing the structure.

```mermaid
flowchart TB
    subgraph workspace [Workspace]
        W1[Folder or Component 1]
        W2[Folder or Component 2]
        W3[Tool or Script]
    end
    W1 --> W2
    W2 --> W3
```

| Artifact | Path | Description |
|----------|------|-------------|
| [Name] | [Path] | [Brief description] |

### 3a. Vault Structure

Diagram of the Obsidian vault layout (folders, MOCs, categorization schema):

```mermaid
flowchart TB
    subgraph vault [Vault]
        V1[Topics]
        V2[Projects]
        V3[MOCs]
        V4[Exchanges]
    end
    V1 --> V2
    V2 --> V3
    V3 --> V4
```

### 3b. Ingestion Pipeline

How to run ingestion:

- **Input format**: JSON, HTML, or Markdown (specify which)
- **Input location**: `workspace/input/`
- **Output location**: `workspace/vault/`
- **Command or script**: [Describe how to run]

### 3c. Categorization Schema

Taxonomy used: tags, folders, relationships between notes.

### 3d. Agent Q&A Usage

How to prompt Cursor agents to query the vault: scope by path, tag, or note; include context when narrowing; use consistent terminology (exchange, note, MOC).

### 4. How to Use It

Step-by-step instructions for the user:

1. Step 1
2. Step 2
3. Step 3

Include any prerequisites (e.g., Python 3.10+, API keys).

### 5. Next Steps

Suggested follow-up actions or improvements.

### 6. Technical Ledger Reference

Link to or summarize `technical_ledger.md` for maintenance knowledge.

---

## Filename Convention

Use: `YYYY-MM-DD_HHMMSS_workshop-report.md`

Example: `2026-02-06_143022_workshop-report.md`

---

## Customization Notes (Architect)

When customizing for a goal, you may:

- Add goal-specific sections (e.g., "API Endpoints", "Test Commands")
- Adjust section order
- Add required subsections
- Specify diagram type (flowchart, sequence, etc.)

Do not remove: Executive Summary, What Was Done, What Was Created, How to Use It.
