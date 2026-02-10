# Complex Feature Development

## Use Case

Use when implementing a non-trivial feature that requires multiple steps. Break the work into ordered steps, list requirements, and define success criteria. Reference the project and related files with @-mentions.

## Template

```
Implement {feature_name}:

Context:
- Project: @README.md
- Related: @{related_file_1}, @{related_file_2}
- Pattern: Follow @{pattern_file}

Steps:
1. {step_1}
2. {step_2}
3. {step_3}

Requirements:
- {requirement_1}
- {requirement_2}
- {requirement_3}

Success Criteria:
- [ ] {criterion_1}
- [ ] {criterion_2}
- [ ] {criterion_3}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {feature_name} | Feature to implement | "user profile management" |
| {related_file_1} | Related file path | models/user.py |
| {pattern_file} | Pattern to follow | examples/feature-pattern.md |
| {step_1} | First step | "Create profile model and migration" |
| {requirement_1} | First requirement | "Use existing auth middleware" |
| {criterion_1} | First success criterion | "All endpoints work" |

## Example

```
Implement user profile management:

Context:
- Project: @README.md
- Related: @models/user.py, @routes/auth.py
- Pattern: Follow @routes/example.py structure

Steps:
1. Add profile fields to user model
2. Create profile routes (GET, PUT, DELETE)
3. Add validation and error handling
4. Write tests
5. Update API documentation

Requirements:
- Use existing authentication middleware
- Validate all inputs
- Handle errors gracefully
- Include comprehensive tests

Success Criteria:
- [ ] All endpoints work
- [ ] Authentication required
- [ ] Input validation in place
- [ ] Tests passing (85%+ coverage)
- [ ] Documentation updated
```

## Tips / Best Practices

- Break complex features into 3–6 steps
- Reference README for project context
- Follow existing patterns with @
- Use checklist-style success criteria
- Iterate: start high-level, refine based on results

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
