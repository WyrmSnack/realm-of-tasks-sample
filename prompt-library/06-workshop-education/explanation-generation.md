# Explanation Generation

## Use Case

Use when creating educational content that explains a concept to a specific audience. Tailors depth and examples to audience background. Produces structured explanations with what, how, why, when, and examples.

## Template

```
Explain {concept} in a way that's accessible to {audience} with {background}.

Include:
- What it is
- How it works
- Why it's useful
- When to use it
- Common examples
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {concept} | Concept to explain | "REST APIs", "recursion" |
| {audience} | Target audience | "beginners", "senior developers" |
| {background} | Audience background | "Python experience, no web dev" |

## Example

```
Explain REST APIs in a way that's accessible to beginners with Python experience but no web development background.

Include:
- What it is
- How it works
- Why it's useful
- When to use it
- Common examples
```

```
Explain recursion in a way that's accessible to intermediate programmers with experience in loops and functions.

Include:
- What it is
- How it works
- Why it's useful
- When to use it
- Common examples
```

## Tips / Best Practices

- Match audience and background to avoid over/under-explaining
- Request structure (what, how, why, when) for consistency
- Ask for common examples to ground the explanation
- Iterate: refine audience/background if output is off

## Source

- AI-Agents-Workshop-Class/Templates/prompt-templates.md
