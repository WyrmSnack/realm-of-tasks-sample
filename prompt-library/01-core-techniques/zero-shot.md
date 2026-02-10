# Zero-Shot Prompting

## Use Case

Use zero-shot prompting when the task is simple, well-understood, and the model has strong prior knowledge. Ideal for general-purpose requests and quick tasks where you don't need to show examples.

## Template

```
[Clear instruction] + [Requirements] + [Format]

{instruction}

Requirements:
- {requirement_1}
- {requirement_2}

Output format: {format}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {instruction} | The main task to perform | "Translate this sentence to Spanish" |
| {requirement_1} | Specific constraint or requirement | "Keep the same tone" |
| {requirement_2} | Additional constraint | "Use formal language" |
| {format} | Desired output structure | "2-3 sentences" |

## Example

```
Translate this sentence to Spanish: 'Hello, how are you?'
```

```
Explain what a REST API is in 2-3 sentences.
```

```
Write a Python function that takes a list of numbers and returns the sum.
Requirements:
- Handle empty lists (return 0)
- Include type hints
Output format: Valid Python with docstring
```

## Tips / Best Practices

- Be very clear and specific
- Use common, well-understood tasks
- Don't assume the model knows everything
- Verify outputs
- Add requirements and format when the task has multiple valid interpretations

## Source

- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
