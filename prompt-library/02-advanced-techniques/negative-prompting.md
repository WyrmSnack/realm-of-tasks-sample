# Negative Prompting

## Use Case

Use negative prompting when you need to explicitly exclude certain behaviors, patterns, or outputs. Stating what you don't want prevents common mistakes and guides the model away from undesirable solutions.

## Template

```
{task_description}

Do NOT:
- {restriction_1}
- {restriction_2}
- {restriction_3}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {task_description} | The main task | "Write a Python function to process data" |
| {restriction_1} | First thing to avoid | "Use global variables" |
| {restriction_2} | Second thing to avoid | "Modify input data in place" |
| {restriction_3} | Third thing to avoid | "Include print statements" |

## Example

```
Write a Python function to process data.

Do NOT:
- Use global variables
- Modify input data in place
- Use deprecated libraries
- Include print statements
```

**For code review:**
```
Review this code. Do NOT:
- Suggest changes that break the existing API
- Recommend external dependencies without justification
- Propose optimizations that reduce readability
```

**For documentation:**
```
Generate API documentation. Do NOT:
- Include implementation details
- Use jargon without defining it
- Exceed 2 paragraphs per endpoint
```

## Tips / Best Practices

- Be specific about restrictions
- Focus on high-impact exclusions
- Combine with positive requirements for clarity
- Use for security-sensitive or compliance-critical outputs
- Avoid overly long restriction lists (prioritize)

## Source

- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
