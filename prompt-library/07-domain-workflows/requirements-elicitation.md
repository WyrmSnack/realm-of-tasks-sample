# Requirements Elicitation

## Use Case

Use when starting a new project or feature to brainstorm, organize, and document requirements with AI assistance. LLMs help structure information and suggest possibilities; humans validate with stakeholders and provide domain context. Use iteratively: problem statement → features → user stories → PRD → edge cases.

## Template: Problem Statement

```
I need to build a system for {problem_description}.

Help me identify:
1. Who are the users?
2. What are their main goals?
3. What problems does this solve?
4. What are the key features needed?
5. What are potential constraints or limitations?
```

## Template: Feature Brainstorming

```
I'm building a {system_type}. Help me brainstorm:
- Core features required for MVP
- Nice-to-have features for future
- Features for different user types: {user_types}
- Edge cases and scenarios to consider
```

## Template: User Story Generation

```
Based on these requirements: {requirements}

Generate user stories in format: "As a [user], I want [goal] so that [benefit]"

Include:
- 5-10 stories with different user types
- Acceptance criteria for each story
- Priority suggestions (must-have, should-have, could-have)
```

## Template: Requirements Organization

```
Organize these requirements into a Product Requirements Document:

Requirements: {requirements_list}
User Stories: {user_stories_list}

Structure:
1. Executive Summary
2. Problem Statement
3. User Personas
4. Features (categorized by priority)
5. Non-functional Requirements
6. Constraints and Assumptions
7. Success Metrics
```

## Template: Edge Case Identification

```
For this system: {system_description}

Identify:
- Edge cases to consider
- Error scenarios
- Boundary conditions
- Failure modes
- Security considerations
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {problem_description} | High-level problem | "task management for remote teams" |
| {system_type} | Type of system | "SaaS application", "CLI tool" |
| {user_types} | User personas | "admin, developer, end-user" |
| {requirements} | Existing requirements | "Auth, CRUD, notifications" |
| {requirements_list} | List of requirements | Bullet list |
| {user_stories_list} | Generated stories | From previous step |
| {system_description} | System overview | From PRD |

## Pipeline (Typical Order)

1. Problem Statement Definition
2. Feature Brainstorming
3. User Story Generation
4. Requirements Organization (PRD)
5. Edge Case Identification
6. Human Validation and Refinement

## Tips / Best Practices

- Start with a clear problem statement
- Use iterative refinement: broad → narrow
- Always validate with stakeholders
- Provide domain context (business rules, constraints)
- Use AI for structure and brainstorming; humans decide priorities
- Document AI suggestions and your refinements

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Requirements Elicitation with LLMs.md
- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
