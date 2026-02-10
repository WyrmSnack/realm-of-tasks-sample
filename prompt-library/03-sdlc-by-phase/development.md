# Development

## Use Case

Use these prompts during the Development phase for code generation and refactoring. Provide specific requirements, include examples of desired patterns, and specify error handling and edge cases. Always review and test generated code.

## Template: Code Generation

```
Write a {language} function that {does_what}

Requirements:
- {requirement_1}
- {requirement_2}

Include: error handling, type hints, docstrings
```

## Template: Refactoring

```
Refactor this code to:
- Improve readability
- Add error handling
- Follow {language} best practices

Maintain the same functionality.

[Code to refactor]
```

## Template: Pattern-Based Generation

```
Write a {language} function that {does_what}
Follow the pattern in {example_file}.

Requirements:
- {requirement_1}
- {requirement_2}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {language} | Programming language | "Python", "TypeScript" |
| {does_what} | Function purpose | "validates email addresses" |
| {requirement_1} | First requirement | "Handle empty input" |
| {requirement_2} | Second requirement | "Return boolean" |
| {example_file} | Reference file for pattern | "@utils/validation.py" |

## Example

```
Write a Python function that validates email addresses.

Requirements:
- Check format (RFC 5322 simplified)
- Verify domain has MX record
- Handle empty and None input

Include: error handling, type hints, docstrings
```

```
Refactor this code to:
- Improve readability
- Add error handling
- Follow Python best practices

Maintain the same functionality.

def process(data):
    r = []
    for i in data:
        if i.get('status') == 'active':
            r.append(i)
    return sorted(r, key=lambda x: x['name'])
```

## Tips / Best Practices

- Provide specific requirements
- Include examples of desired patterns
- Specify error handling and edge cases
- Review and test all generated code
- Use @-mentions in Cursor to reference existing code

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
- Digital-ToolBox/Data-Engineering-Vault/Concepts/Prompt Engineering Patterns.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
