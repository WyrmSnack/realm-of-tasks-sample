# Prompt Library

A curated collection of prompting techniques and use-case templates extracted from the Multi-Agent-System-Generated-Software-Engineering codebase. Use these templates to get consistent, high-quality results from AI tools across software development workflows.

## How to Use

1. **Copy-paste**: Each template file contains a ready-to-use prompt. Copy the template block and paste into your AI tool (Cursor, ChatGPT, Claude, etc.).

2. **Variable substitution**: Replace `{placeholders}` with your specific values. Each file includes a Variables table with descriptions and examples.

3. **Combine techniques**: Mix core techniques (e.g., Chain-of-Thought) with domain templates (e.g., Code Review) for best results.

4. **Iterate**: Start with a template, refine based on output, and build on previous responses.

## Library Structure

| Directory | Purpose |
|-----------|---------|
| [01-core-techniques](01-core-techniques/) | Foundational patterns: Zero-shot, Few-shot, Chain-of-Thought, Self-Consistency, Defensive Prompting |
| [02-advanced-techniques](02-advanced-techniques/) | Output contracts, prompt chaining, constraints, agent role templates |
| [03-sdlc-by-phase](03-sdlc-by-phase/) | Phase-specific templates: Planning, Design, Development, Testing, Deployment |
| [04-cursor-specific](04-cursor-specific/) | Cursor.AI patterns: @-mentions, multi-file generation, context management |
| [05-agent-roles](05-agent-roles/) | Agent system prompts: Orchestrator, Reviewer, canonical role template |
| [06-workshop-education](06-workshop-education/) | Content generation: explanations, exercises, rubrics, curriculum |
| [07-domain-workflows](07-domain-workflows/) | Domain workflows: Requirements elicitation, code review, debugging |

## Quick Reference: Techniques to Use Cases

```mermaid
flowchart TD
    subgraph Core [Core Techniques]
        ZS[Zero-Shot]
        FS[Few-Shot]
        COT[Chain-of-Thought]
        SC[Self-Consistency]
        DP[Defensive Prompting]
    end
    
    subgraph SDLC [SDLC Phases]
        P[Planning]
        D[Design]
        DEV[Development]
        T[Testing]
        DEP[Deployment]
    end
    
    subgraph UseCases [Use Cases]
        REQ[Requirements Elicitation]
        ARCH[Architecture Design]
        CODE[Code Generation]
        REVIEW[Code Review]
        TEST[Test Generation]
    end
    
    ZS --> REQ
    FS --> CODE
    COT --> ARCH
    COT --> REVIEW
    SC --> TEST
    DP --> REQ
    P --> REQ
    D --> ARCH
    DEV --> CODE
    T --> TEST
    REVIEW --> CODE
```

## Source Attribution

| Content | Source Path |
|---------|-------------|
| Core techniques (Zero-shot, Few-shot, CoT, Self-Consistency) | AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md |
| Defensive prompting, System vs User | AI-Assisted-Programming-Workshop/Phase2-AI-ML-Fundamentals/02.04-Prompt-Engineering.ipynb |
| Prompt chaining, Negative, Constraint-based | AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md |
| Output contracts, Agent roles, Weighted concepts | Isorythm/isorythm-theory/Better Prompts Research.md |
| SDLC phase prompts | Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md |
| Prompt patterns concept | Digital-ToolBox/Data-Engineering-Vault/Concepts/Prompt Engineering Patterns.md |
| Quick reference | AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md |
| Cursor-specific patterns | AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md |
| Agent system prompts | agents-prompts/01-chief-editor-agent.md, 02-technical-accuracy-reviewer-agent.md |
| Workshop templates | AI-Agents-Workshop-Class/Templates/prompt-templates.md |
| Requirements elicitation | Digital-ToolBox/Data-Engineering-Vault/Workflows/Requirements Elicitation with LLMs.md |
| Code review | Digital-ToolBox/Data-Engineering-Vault/Workflows/Code Review with AI.md |

## Template Format

Each prompt template file follows this structure:

- **Use Case**: When to use this pattern
- **Template**: Copy-pasteable prompt with `{variables}`
- **Variables**: Table of placeholders with descriptions and examples
- **Example**: Concrete filled-in example
- **Tips / Best Practices**: Bullet list of recommendations
- **Source**: Attribution to source files
