# Testing

## Use Case

Use these prompts during the Testing phase for test generation and edge case identification. Specify test framework and patterns. Request comprehensive coverage including edge cases and error scenarios. Review tests to ensure they verify correct behavior.

## Template: Test Generation

```
Generate {test_framework} tests for: {target}

Include: happy path, edge cases, error cases
Use fixtures where appropriate.
Achieve {coverage}%+ coverage.
```

## Template: Edge Case Identification

```
Identify edge cases for: {function}

Include: empty inputs, null values, boundary conditions, invalid types
Generate tests for each edge case.
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {test_framework} | Testing framework | "pytest", "jest", "unittest" |
| {target} | Code to test | "validate_email function", "@routes/api.py" |
| {coverage} | Coverage target | 80, 85 |
| {function} | Function to analyze | "process_payment" |

## Example

```
Generate pytest tests for: validate_email function

Include: happy path, edge cases, error cases
Use fixtures where appropriate.
Achieve 80%+ coverage.
```

```
Identify edge cases for: process_payment

Include: empty inputs, null values, boundary conditions, invalid types
Generate tests for each edge case.
```

**For API endpoints:**
```
Generate pytest tests for: @routes/api.py

Include: happy path, edge cases, error cases
Use fixtures where appropriate.
Mock external dependencies.
Achieve 85%+ coverage.
```

## Tips / Best Practices

- Specify test framework and patterns
- Request comprehensive coverage
- Include edge cases and error scenarios
- Review tests to ensure they verify correct behavior
- Use fixtures for test data
- Mock external dependencies

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
- Digital-ToolBox/Data-Engineering-Vault/Concepts/Prompt Engineering Patterns.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
