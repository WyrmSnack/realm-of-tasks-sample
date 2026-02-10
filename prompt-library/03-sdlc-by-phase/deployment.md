# Deployment

## Use Case

Use these prompts during the Deployment phase for CI/CD workflows, runbooks, and automation. Specify environment and constraints. Request rollback procedures and verification steps. Test in non-production first.

## Template: CI/CD Workflow

```
Create a {ci_cd_tool} workflow for: {project_type}

Include: {steps}
Run on: {triggers}
Deploy to {environments}.
```

## Template: Runbook Generation

```
Create a runbook for: {task}

Include: prerequisites, step-by-step instructions, verification, rollback
Format as markdown with clear sections.
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {ci_cd_tool} | CI/CD platform | "GitHub Actions", "GitLab CI" |
| {project_type} | Type of project | "Python package", "Node.js API" |
| {steps} | Pipeline steps | "tests, coverage, linting, deployment" |
| {triggers} | When to run | "push and pull requests" |
| {environments} | Deployment targets | "staging on merge to main, production on tags" |
| {task} | Task to document | "database migration", "incident response" |

## Example

```
Create a GitHub Actions workflow for: Python FastAPI project

Include: tests, coverage, linting, deployment
Run on: push and pull requests
Deploy to staging on merge to main, production on tags.
```

```
Create a runbook for: database migration

Include: prerequisites, step-by-step instructions, verification, rollback
Format as markdown with clear sections.
```

**Detailed runbook:**
```
Create a runbook for: production deployment

Include:
- Prerequisites (credentials, access)
- Step-by-step deployment instructions
- Verification steps (health checks, smoke tests)
- Rollback procedure
- Contact information for escalation

Format as markdown with clear sections.
```

## Tips / Best Practices

- Specify environment and constraints
- Request rollback procedures
- Include verification steps
- Test in non-production first
- Document deployment patterns for your stack

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
- Digital-ToolBox/Data-Engineering-Vault/Concepts/Prompt Engineering Patterns.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
