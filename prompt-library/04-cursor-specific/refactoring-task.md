# Refactoring Task

## Use Case

Use when refactoring existing code to improve quality, follow a new pattern, or fix structural issues. Provide the current file, target pattern, and related files. Include analysis of current issues and verification steps.

## Template

```
Refactor @{target_file}:

Context:
- Current: @{target_file}
- Target pattern: @{example_file}
- Related files: @{related_file}

Analysis:
- Current issues: {issues}
- Improvements needed: {improvements}
- Target pattern: {pattern_description}

Steps:
1. Analyze current implementation
2. Design refactored version
3. Implement refactoring
4. Update tests
5. Verify functionality maintained

Success Criteria:
- [ ] Functionality maintained
- [ ] Code quality improved
- [ ] Tests updated and passing
- [ ] Documentation updated
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {target_file} | File to refactor | module/old_code.py |
| {example_file} | Pattern to follow | module/example.py |
| {related_file} | Related files | module/related.py |
| {issues} | Current problems | "Nested loops, no error handling" |
| {improvements} | Desired changes | "Extract functions, add type hints" |
| {pattern_description} | Pattern summary | "Repository pattern with interfaces" |

## Example

```
Refactor authentication system from session-based to JWT:

Context:
- Current: @middleware/session_auth.py
- Target: Follow @middleware/jwt_example.py pattern
- Related: @routes/auth.py, @models/user.py

Analysis:
- Current issues: Session storage, no token refresh
- Improvements needed: JWT tokens, refresh flow
- Target pattern: JWT middleware with token validation

Steps:
1. Analyze current session implementation
2. Design JWT-based system
3. Implement JWT middleware
4. Migrate endpoints incrementally
5. Update tests
6. Remove old session code

Success Criteria:
- [ ] JWT authentication working
- [ ] All endpoints migrated
- [ ] Tests passing
- [ ] Old code removed
- [ ] Documentation updated
```

## Tips / Best Practices

- Always reference target pattern with @
- Document current issues before refactoring
- Verify functionality after each major change
- Update tests as part of the refactor
- Break large refactors into smaller PRs

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
