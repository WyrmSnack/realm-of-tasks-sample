# Multi-File Code Generation

## Use Case

Use when implementing features that span multiple files or when you need the AI to maintain consistency across the codebase. Cursor uses @-mentions to inject file context. Provide related files, existing patterns, and clear success criteria.

## Template

```
Context:
- Project: {project_description}
- Related files: @{file1}, @{file2}
- Existing patterns: @{example_file}
- Architecture: {architectural_decisions}

Task: {task_description}
- Goal: {goal}
- Files to create/modify: {file_list}
- Patterns to follow: [Reference with @]
- Success criteria: {success_criteria}

Generate code that:
- Follows existing patterns
- Maintains consistency
- Includes tests
- Is well-documented
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {project_description} | Brief project overview | "FastAPI task management API" |
| {file1}, {file2} | Related file paths | file1.py, file2.py |
| {example_file} | Pattern reference | example.py |
| {architectural_decisions} | Key architecture notes | "Layered architecture, repository pattern" |
| {task_description} | Clear task | "Add profile management endpoints" |
| {goal} | What to achieve | "Users can view and update profiles" |
| {file_list} | Files to touch | "models/user.py, routes/profile.py" |
| {success_criteria} | Checklist | "All endpoints work, tests pass" |

## Example

```
Context:
- Project: FastAPI task management API
- Related files: @models/user.py, @routes/auth.py
- Existing patterns: @routes/example.py
- Architecture: Layered, repository pattern

Task: Add profile management endpoints
- Goal: Users can view and update their profiles
- Files to create/modify: routes/profile.py, models/user.py
- Patterns to follow: @routes/example.py structure
- Success criteria: All endpoints work, auth required, tests pass

Generate code that:
- Follows existing patterns
- Maintains consistency
- Includes tests
- Is well-documented
```

## Tips / Best Practices

- Use @ to reference specific files (Cursor injects their content)
- Reference patterns with @example_file
- List all files to create or modify
- Include measurable success criteria
- Avoid "include entire codebase" – be selective with context

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
