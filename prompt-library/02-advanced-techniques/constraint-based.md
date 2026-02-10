# Constraint-Based Prompting

## Use Case

Use constraint-based prompting when you need strict technical, performance, or structural limits on the output. Setting explicit constraints guides generation toward compliant solutions and prevents over-engineering.

## Template

```
Generate {artifact_type} with these constraints:
- {constraint_1}
- {constraint_2}
- {constraint_3}

Task: {task_description}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {artifact_type} | What to generate | "code", "documentation", "architecture" |
| {constraint_1} | First constraint | "Must be under 50 lines" |
| {constraint_2} | Second constraint | "Must use only standard library" |
| {constraint_3} | Third constraint | "Must have O(n) time complexity" |
| {task_description} | The actual task | "Implement a function to..." |

## Example

```
Generate code that:
- Must be under 50 lines
- Must use only standard library
- Must have O(n) time complexity
- Must be thread-safe

Task: Implement a function to merge two sorted lists.
```

**For API design:**
```
Design a REST API with these constraints:
- Must use HTTP methods correctly (GET, POST, PUT, DELETE)
- Must return appropriate status codes
- Must support pagination for list endpoints
- Must not expose internal IDs in URLs
```

**For documentation:**
```
Write documentation with these constraints:
- Each section under 200 words
- Use active voice only
- Include at least one code example per concept
- No marketing language
```

## Tips / Best Practices

- Specify measurable constraints when possible
- Include performance requirements (complexity, memory)
- Add security constraints for sensitive code
- Balance constraints with feasibility
- State constraints before the task for clarity

## Source

- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
