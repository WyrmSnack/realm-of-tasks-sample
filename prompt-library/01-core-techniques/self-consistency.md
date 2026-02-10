# Self-Consistency Prompting

## Use Case

Use self-consistency when the task requires high accuracy, verification is critical, or you want to reduce errors through cross-validation. The model generates multiple solutions and compares them to identify the best or most consistent approach.

## Template

```
Solve this problem three different ways, then:
1. Compare the solutions
2. Verify they're equivalent
3. Identify the most efficient approach
4. Explain any differences

Problem: {problem}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {problem} | The problem to solve (code, logic, design) | "Implement a function to validate email addresses" |

## Example

```
Solve this problem three different ways, then:
1. Compare the solutions
2. Verify they're equivalent
3. Identify the most efficient approach
4. Explain any differences

Problem: Write a Python function that finds the longest common substring between two strings.
```

**For architecture decisions:**
```
Propose three different architecture approaches for: {system_description}

For each approach:
1. Describe the design
2. List pros and cons
3. Compare all three
4. Recommend the best fit and explain why
```

## Tips / Best Practices

- Use for important tasks requiring accuracy
- Effective for quality assurance and verification
- Helps catch reasoning errors when solutions diverge
- Combine with chain-of-thought for complex problems
- Specify the number of solutions (e.g., "three different ways")

## Source

- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
