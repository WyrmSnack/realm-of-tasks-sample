# Prompt Chaining

## Use Case

Use prompt chaining when a task is too complex for a single prompt. Break the work into smaller, sequenced prompts and pass outputs from one step as inputs to the next. Improves quality by focusing each prompt on a narrow subtask.

## Template

```
Prompt 1: {first_task}
[Execute and capture output]

Prompt 2: {second_task}
Input: [Output from Prompt 1]
[Execute and capture output]

Prompt 3: {third_task}
Input: [Output from Prompt 2]
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {first_task} | Initial subtask | "Analyze this code and identify all functions" |
| {second_task} | Dependent subtask | "For each function, generate unit tests" |
| {third_task} | Final subtask | "Review the tests for completeness" |

## Example

**Code analysis chain:**
```
Prompt 1: "Analyze this code and identify all functions"
Prompt 2: "For each function, generate unit tests"
Prompt 3: "Review the tests for completeness"
Prompt 4: "Generate documentation for all functions"
```

**Requirements chain:**
```
Prompt 1: "Extract user stories from this requirements document"
Prompt 2: "For each user story, generate acceptance criteria"
Prompt 3: "Prioritize the stories and identify dependencies"
```

## Tips / Best Practices

- Divide into logically independent subtasks
- Ensure each step has clear inputs and outputs
- Validate intermediate outputs before passing to next step
- Build incrementally; combine results at the end
- Consider error handling if an intermediate step fails

## Source

- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
