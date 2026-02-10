# Code Review with AI

## Use Case

Use when reviewing code changes (PR, diff, or code block) with AI assistance. AI identifies issues, security vulnerabilities, and improvements; humans validate findings and make final decisions. Use for initial review, security review, and quality review.

## Template: Initial Review

```
Review this code for:
- Security issues (SQL injection, XSS, authentication, authorization)
- Performance problems (N+1 queries, inefficient algorithms)
- Code quality (readability, maintainability, best practices)
- Potential bugs (logic errors, edge cases, error handling)
- Testing adequacy (test coverage, test quality)

[Code to review]

Provide:
- Overall assessment
- Specific issues found
- Severity of each issue
- Suggestions for improvement
- Code examples for fixes
```

## Template: Security Review

```
Review this code for security vulnerabilities:

[Code to review]

Check for:
- SQL injection
- XSS vulnerabilities
- Authentication/authorization issues
- Input validation
- Exposed secrets
- Insecure defaults
- OWASP Top 10 issues

Provide specific security recommendations.
```

## Template: Quality Review

```
Review this code for quality issues:

[Code to review]

Check for:
- Code readability
- Maintainability
- Code duplication
- Naming conventions
- Code organization
- Documentation
- Best practices adherence

Suggest specific improvements.
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| [Code to review] | Code block, file path, or diff | Paste code or @file.py |

## Example: API Endpoint Review

```
Review this FastAPI endpoint for issues:

@app.post("/api/users/{user_id}/tasks")
def create_task_for_user(
    user_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db)
):
    task = Task(
        title=task_data.title,
        user_id=user_id,
        description=task_data.description
    )
    db.add(task)
    db.commit()
    return task

Check for:
1. Security issues (authentication, authorization, input validation)
2. Code quality (error handling, documentation, best practices)
3. Potential bugs (edge cases, error conditions)
4. Performance issues (database queries, N+1 problems)
5. Testing considerations

Provide specific, actionable feedback.
```

## Pipeline (Typical Order)

1. Initial AI Review
2. Security Review
3. Quality Review
4. Human Review and Validation
5. Issue Resolution
6. Final Review and Approval

## Tips / Best Practices

- Use AI to catch common issues; always validate findings
- Consider business context (AI doesn't know your domain)
- Prioritize issues (must-fix vs nice-to-have)
- Use AI for security review to catch common vulnerabilities
- Combine with static analysis tools for coverage
- Always have human final approval

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Code Review with AI.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
