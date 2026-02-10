# Quiz Generation

## Use Case

Use when creating multiple choice questions for assessments. Produces questions with 4 options (1 correct, 3 plausible distractors), explanations for correct answers, and difficulty appropriate to audience. Good for knowledge checks and formative assessment.

## Template

```
Create 10 multiple choice questions for {topic} at {difficulty} level.

Each question should:
- Test understanding of {concept}
- Have 4 options (1 correct, 3 plausible distractors)
- Include explanation for correct answer
- Be appropriate for {audience}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {topic} | Subject | "REST APIs", "Python basics" |
| {difficulty} | Level | "beginner", "intermediate", "advanced" |
| {concept} | Focus concept | "HTTP methods", "variable scope" |
| {audience} | Target audience | "workshop participants", "CS students" |

## Example

```
Create 10 multiple choice questions for REST API design at intermediate level.

Each question should:
- Test understanding of HTTP methods and status codes
- Have 4 options (1 correct, 3 plausible distractors)
- Include explanation for correct answer
- Be appropriate for developers with basic web experience
```

```
Create 10 multiple choice questions for Prompt Engineering at beginner level.

Each question should:
- Test understanding of prompt structure and context
- Have 4 options (1 correct, 3 plausible distractors)
- Include explanation for correct answer
- Be appropriate for workshop participants new to AI tools
```

## Tips / Best Practices

- Use plausible distractors (common misconceptions)
- Include explanations for learning value
- Match difficulty to audience
- Vary question types (recall, application, analysis)
- Review for accuracy before use

## Source

- AI-Agents-Workshop-Class/Templates/prompt-templates.md
