# MASGSE Manual Revision Agent System

## Overview

This folder contains agent definitions for the multi-agent system responsible for integrating research reports into the MASGSE Manual v0.81.

**Total Agents**: 15  
**Research Reports to Process**: 11  
**Target Output**: mas-manual-v0.81.md

---

## Agent Roster

| # | Agent ID | Role | Type | File |
|---|----------|------|------|------|
| 1 | `chief-editor-001` | Chief Editor | Orchestrator | `01-chief-editor-agent.md` |
| 2 | `tech-accuracy-001` | Technical Accuracy Reviewer | QA/Validator | `02-technical-accuracy-reviewer-agent.md` |
| 3 | `arch-specialist-001` | Architecture Specialist | Domain Specialist | `03-architecture-specialist-agent.md` |
| 4 | `security-specialist-001` | Security & Governance Specialist | Domain Specialist | `04-security-governance-specialist-agent.md` |
| 5 | `orchestration-specialist-001` | Orchestration & Coordination Specialist | Domain Specialist | `05-orchestration-coordination-specialist-agent.md` |
| 6 | `standards-specialist-001` | Standards & Interoperability Specialist | Domain Specialist | `06-standards-interoperability-specialist-agent.md` |
| 7 | `production-specialist-001` | Production & AgentOps Specialist | Domain Specialist | `07-production-agentops-specialist-agent.md` |
| 8 | `pattern-librarian-001` | Pattern Librarian | Reference Author | `08-pattern-librarian-agent.md` |
| 9 | `workflow-author-001` | Workflow Card Author | Reference Author | `09-workflow-card-author-agent.md` |
| 10 | `tool-author-001` | Tool Card Author | Reference Author | `10-tool-card-author-agent.md` |
| 11 | `glossary-curator-001` | Glossary Curator | Reference Author | `11-glossary-curator-agent.md` |
| 12 | `structural-reviewer-001` | Structural Coherence Reviewer | QA | `12-structural-coherence-reviewer-agent.md` |
| 13 | `redundancy-eliminator-001` | Redundancy Eliminator | QA | `13-redundancy-eliminator-agent.md` |
| 14 | `example-generator-001` | Example & Diagram Generator | QA/Enhancement | `14-example-diagram-generator-agent.md` |
| 15 | `clarity-reviewer-001` | Accessibility & Clarity Reviewer | QA | `15-accessibility-clarity-reviewer-agent.md` |

---

## Agent Capability Matrix

| Agent | Read Manual | Read Research | Write Content | Review Content | Approve Changes |
|-------|:-----------:|:-------------:|:-------------:|:--------------:|:---------------:|
| Chief Editor | ✓ | ✓ | ✓ | ✓ | ✓ |
| Technical Accuracy Reviewer | ✓ | ✓ | ✗ | ✓ | ✗ |
| Architecture Specialist | ✓ | ✓ | ✓ | ✗ | ✗ |
| Security & Governance Specialist | ✓ | ✓ | ✓ | ✗ | ✗ |
| Orchestration & Coordination Specialist | ✓ | ✓ | ✓ | ✗ | ✗ |
| Standards & Interoperability Specialist | ✓ | ✓ | ✓ | ✗ | ✗ |
| Production & AgentOps Specialist | ✓ | ✓ | ✓ | ✗ | ✗ |
| Pattern Librarian | ✓ | ✓ | ✓ | ✗ | ✗ |
| Workflow Card Author | ✓ | ✓ | ✓ | ✗ | ✗ |
| Tool Card Author | ✓ | ✓ | ✓ | ✗ | ✗ |
| Glossary Curator | ✓ | ✓ | ✓ | ✗ | ✗ |
| Structural Coherence Reviewer | ✓ | ✗ | ✗ | ✓ | ✗ |
| Redundancy Eliminator | ✓ | ✗ | ✓ | ✓ | ✗ |
| Example & Diagram Generator | ✓ | ✓ | ✓ | ✗ | ✗ |
| Accessibility & Clarity Reviewer | ✓ | ✗ | ✗ | ✓ | ✗ |

---

## Research Report Assignments

| Research Report | Primary Agent(s) |
|-----------------|------------------|
| Synchronization-Dynamics-for-MASGSE | Architecture, Orchestration |
| AgentNet++ | Architecture |
| Skills-vs-Agents-in-MASGSE | Standards |
| Open-Standards-for-Interoperable-Agents | Standards |
| Multi-Turn Coordination in MAS | Orchestration |
| Vulnerability-of-Agent-Generated-Code | Security |
| Trusted-AI-Agents-in-the-Cloud-(Omega) | Security, Architecture |
| Toward-a-Safe-Internet-of-Agents | Security |
| Scaling-Agent-Systems | Architecture, Production |
| Multi-Agent-Collaboration-via-Evolving-Orchestration | Orchestration |
| Measuring Agents in Production | Production |

---

## Execution Topology

```
                         ┌─────────────────────────┐
                         │    Chief Editor Agent   │
                         │     (Orchestrator)      │
                         └───────────┬─────────────┘
                                     │
          ┌──────────────────────────┼──────────────────────────┐
          │                          │                          │
          ▼                          ▼                          ▼
┌─────────────────────┐   ┌─────────────────────┐   ┌─────────────────────┐
│  Domain Specialists │   │  Reference Authors  │   │  Quality Assurance  │
│     (5 agents)      │   │     (4 agents)      │   │     (4 agents)      │
├─────────────────────┤   ├─────────────────────┤   ├─────────────────────┤
│ • Architecture      │   │ • Pattern Librarian │   │ • Structural        │
│ • Security          │   │ • Workflow Author   │   │ • Redundancy        │
│ • Orchestration     │   │ • Tool Author       │   │ • Example Generator │
│ • Standards         │   │ • Glossary Curator  │   │ • Clarity Reviewer  │
│ • Production        │   │                     │   │                     │
└─────────────────────┘   └─────────────────────┘   └─────────────────────┘
          │                          │                          │
          └──────────────────────────┼──────────────────────────┘
                                     │
                                     ▼
                         ┌─────────────────────────┐
                         │  Technical Accuracy     │
                         │      Reviewer           │
                         └─────────────────────────┘
```

---

## Execution Phases

| Phase | Duration | Active Agents | Activities |
|-------|----------|---------------|------------|
| **1. Planning** | Day 1 | Chief Editor | Review plans, validate scope, assign tasks |
| **2. Domain Integration** | Days 2-4 | 5 Domain Specialists (parallel) | Draft new sections per domain |
| **3. Reference Creation** | Days 3-5 | 4 Reference Authors (parallel) | Create patterns, workflows, tools, glossary |
| **4. Technical Review** | Days 4-6 | Technical Accuracy Reviewer | Validate all new content |
| **5. Quality Assurance** | Days 5-7 | 4 QA Agents (parallel) | Structure, redundancy, examples, clarity |
| **6. Finalization** | Day 8 | Chief Editor | Final review, merge, produce v0.81 |

---

## Deliverables Summary

| Category | Count | Responsible Agent(s) |
|----------|-------|---------------------|
| New Manual Sections | ~25 | Domain Specialists |
| New Patterns | 51+ | Pattern Librarian |
| New Workflows | 16 | Workflow Card Author |
| New Tool Cards | 18 | Tool Card Author |
| New Glossary Terms | 35 | Glossary Curator |
| New Appendices | 3 | Various |

---

## Communication Protocols

### Task Assignment (Chief Editor → Specialists)
```yaml
message_type: task_assignment
payload:
  task_id: string
  agent_id: string
  description: string
  inputs: list[resource]
  expected_outputs: list[artifact]
  deadline: timestamp
  priority: high|medium|low
```

### Progress Update (Specialists → Chief Editor)
```yaml
message_type: progress_update
payload:
  task_id: string
  status: in_progress|blocked|complete
  completion_percentage: number
  blockers: list[string]
  artifacts_produced: list[artifact]
```

### Review Request (Specialists → Technical Accuracy Reviewer)
```yaml
message_type: review_request
payload:
  content_id: string
  content_type: section|pattern|workflow|tool|glossary
  source_agent: string
  content: markdown
  source_references: list[citation]
```

### Review Response (Technical Accuracy Reviewer → Specialists)
```yaml
message_type: review_response
payload:
  content_id: string
  verdict: approved|needs_revision|rejected
  issues: list[issue]
  recommendations: list[string]
```

---

## Quality Gates

### Gate 1: Draft Completeness
- [ ] All assigned sections drafted
- [ ] All patterns follow template
- [ ] All workflows are actionable
- [ ] All tools have interfaces defined

### Gate 2: Technical Accuracy
- [ ] All claims verified against sources
- [ ] No Critical issues outstanding
- [ ] All terminology consistent

### Gate 3: Structural Integrity
- [ ] TOC matches content
- [ ] All cross-references valid
- [ ] No orphaned sections

### Gate 4: Final Quality
- [ ] Clarity score ≥ 4
- [ ] No redundant content
- [ ] Examples provided
- [ ] Diagrams renderable

---

## Files in This Directory

```
agents-prompts/
├── 00-agent-system-index.md          # This file
├── 01-chief-editor-agent.md          # Orchestrator
├── 02-technical-accuracy-reviewer-agent.md
├── 03-architecture-specialist-agent.md
├── 04-security-governance-specialist-agent.md
├── 05-orchestration-coordination-specialist-agent.md
├── 06-standards-interoperability-specialist-agent.md
├── 07-production-agentops-specialist-agent.md
├── 08-pattern-librarian-agent.md
├── 09-workflow-card-author-agent.md
├── 10-tool-card-author-agent.md
├── 11-glossary-curator-agent.md
├── 12-structural-coherence-reviewer-agent.md
├── 13-redundancy-eliminator-agent.md
├── 14-example-diagram-generator-agent.md
└── 15-accessibility-clarity-reviewer-agent.md
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-12-11 | Initial agent system definition |

