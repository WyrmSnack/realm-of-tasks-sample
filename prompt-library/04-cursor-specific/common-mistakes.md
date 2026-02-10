# Common Prompting Mistakes

## Use Case

Reference this when prompts produce vague, wrong, or incomplete results. Each mistake has a fix with a before/after example.

## Mistake 1: Too Vague

**Problem:** Ambiguous requests lead to ambiguous outputs.

| Bad | Good |
|-----|------|
| "Add authentication" | "Create JWT-based authentication with login, logout, and token refresh endpoints following the pattern in @routes/example.py" |

## Mistake 2: No Context

**Problem:** AI doesn't know your codebase, patterns, or constraints.

| Bad | Good |
|-----|------|
| "Create user model" | "Create user model in @models/user.py following the pattern in @models/example.py, with fields: email, password, name, created_at" |

## Mistake 3: Too Complex

**Problem:** Single prompt for a large scope leads to incomplete or inconsistent output.

| Bad | Good |
|-----|------|
| "Build entire e-commerce platform" | Break into smaller tasks: "Create product model and API endpoints" → "Create shopping cart functionality" → "Implement checkout process" |

## Mistake 4: Missing Success Criteria

**Problem:** No clear definition of "done" leads to incomplete work.

| Bad | Good |
|-----|------|
| "Add tests" | "Add comprehensive tests for @routes/api.py with 85%+ coverage, testing all endpoints, error cases, and edge cases" |

## Quick Fix Checklist

Before sending a prompt, verify:

- [ ] Task is specific (what exactly to do)
- [ ] Context is provided (@-mentions, patterns)
- [ ] Scope is appropriate (broken down if large)
- [ ] Success criteria are defined (measurable)

## Template: Anti-Pattern → Pattern

```
Instead of: "{vague_request}"

Use: "{specific_task}

Context:
- {context_with_mentions}

Success Criteria:
- [ ] {criterion_1}
- [ ] {criterion_2}
"
```

## Tips / Best Practices

- Start with context, then task, then criteria
- Use @-mentions for files and patterns
- Break "build X" into "create A, then B, then C"
- Define measurable success (coverage %, endpoints, etc.)
- Iterate: refine the prompt based on output

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
