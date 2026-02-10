# Exercise Generation

## Use Case

Use when creating coding exercises for workshops or self-study. Produces a complete exercise with problem statement, I/O examples, constraints, starter code, and progressive hints to support learners.

## Template

```
Create a coding exercise for {concept} suitable for {audience}.

Include:
- Problem statement
- Expected input/output examples
- Constraints
- Starter code template
- 3 progressive hints
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {concept} | Concept being practiced | "functions", "file I/O" |
| {audience} | Target audience | "beginners", "intermediate" |

## Example

```
Create a coding exercise for Python functions suitable for beginners.

Include:
- Problem statement
- Expected input/output examples
- Constraints
- Starter code template
- 3 progressive hints
```

```
Create a coding exercise for REST API design suitable for intermediate developers.

Include:
- Problem statement
- Expected input/output examples
- Constraints
- Starter code template
- 3 progressive hints
```

## Tips / Best Practices

- Match difficulty to audience
- Request 3 progressive hints (scaffolding)
- Include concrete I/O examples
- Provide starter code to reduce friction
- Specify constraints to bound the problem

## Source

- AI-Agents-Workshop-Class/Templates/prompt-templates.md
