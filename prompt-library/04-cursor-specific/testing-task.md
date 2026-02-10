# Testing Task

## Use Case

Use when creating or expanding tests for existing code. Reference the code under test and a test pattern. Specify framework, coverage target, and types of cases (happy path, edge, error). Request mocking of external dependencies.

## Template

```
Create comprehensive tests for @{target_code}:

Context:
- Code: @{target_code}
- Pattern: Follow @{test_example}
- Framework: {test_framework}
- Coverage target: {coverage}%

Requirements:
- Test all {endpoints_or_functions}
- Test success cases
- Test error cases
- Test edge cases
- Mock external dependencies
- Use fixtures for test data

Success Criteria:
- [ ] All tests pass
- [ ] Coverage above target
- [ ] All {endpoints_or_functions} tested
- [ ] Error cases covered
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {target_code} | Code to test | routes/api.py |
| {test_example} | Test pattern to follow | tests/test_example.py |
| {test_framework} | Testing framework | pytest |
| {coverage} | Coverage percentage | 85 |
| {endpoints_or_functions} | What to test | "endpoints", "functions" |

## Example

```
Create comprehensive tests for @routes/api.py:

Context:
- Code: @routes/api.py
- Pattern: Follow @tests/test_example.py
- Framework: pytest
- Coverage target: 85%

Requirements:
- Test all endpoints
- Test success cases
- Test error cases
- Test edge cases
- Mock external dependencies
- Use fixtures for test data

Success Criteria:
- [ ] All tests pass
- [ ] Coverage above target
- [ ] All endpoints tested
- [ ] Error cases covered
```

**For a specific function:**
```
Create pytest tests for @utils/validation.py validate_email:

Context:
- Code: @utils/validation.py
- Pattern: Follow @tests/test_validation_example.py
- Framework: pytest

Requirements:
- Happy path (valid emails)
- Edge cases (empty, None, malformed)
- Error cases (invalid domain)
- Use parametrize for multiple inputs
```

## Tips / Best Practices

- Reference both target code and test pattern with @
- Specify coverage target
- Request fixtures for reusable test data
- Ask for mocking of external services
- Include edge and error cases explicitly

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
