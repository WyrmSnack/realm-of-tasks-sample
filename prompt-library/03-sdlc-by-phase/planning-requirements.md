# Planning & Requirements

## Use Case

Use these prompts during the Planning phase of the SDLC for requirements elicitation, user story generation, and feature identification. Start broad, then narrow based on responses. Always validate with stakeholders.

## Template: Requirements Elicitation

```
I need to build a system for {problem}. Help me identify:
1. Who are the users?
2. What are their main goals?
3. What problems does this solve?
4. What are the key features needed?
5. What are potential constraints or limitations?
```

## Template: User Story Generation

```
Based on these requirements: {requirements}

Generate user stories in format: "As a [user], I want [goal] so that [benefit]"
Include 5-10 stories with different user types.
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {problem} | High-level problem or system description | "task management for remote teams" |
| {requirements} | Existing requirements or feature list | "User auth, task CRUD, notifications" |

## Example

**Requirements elicitation:**
```
I need to build a system for task management for remote teams. Help me identify:
1. Who are the users?
2. What are their main goals?
3. What problems does this solve?
4. What are the key features needed?
5. What are potential constraints or limitations?
```

**User story generation:**
```
Based on these requirements: User authentication, task CRUD, real-time notifications, team workspaces

Generate user stories in format: "As a [user], I want [goal] so that [benefit]"
Include 5-10 stories with different user types.
```

## Tips / Best Practices

- Start broad, then narrow
- Ask for multiple perspectives
- Request edge cases and scenarios
- Validate with stakeholders
- Use AI for structure and brainstorming; humans decide priorities

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
- Digital-ToolBox/Data-Engineering-Vault/Workflows/Requirements Elicitation with LLMs.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
