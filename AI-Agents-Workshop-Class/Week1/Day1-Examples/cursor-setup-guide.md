# Cursor.AI Setup Guide

## Quick Start

### Installation Steps

1. **Download Cursor.AI**
   - Visit https://cursor.com/
   - Click "Download" for your operating system
   - Run the installer
   - Follow installation wizard

2. **First Launch**
   - Sign up for a Cursor.AI account (or sign in if you have one)
   - Complete initial onboarding
   - Choose your AI model preference (if prompted)
   - Verify agent capabilities are available (may require subscription)

3. **Verify Installation**
   - Cursor.AI should open successfully
   - You should see the editor interface
   - Check that you can access Chat, Composer, and Agent features
   - Verify you can open/create files

## Understanding Cursor.AI Interface

### Chat Mode (`Cmd/Ctrl + L`)

**Purpose**: Interactive Q&A and code explanations

**How to Use**:
- Press `Cmd/Ctrl + L` to open Chat
- Type your question or request
- Agent provides responses and suggestions
- Use for understanding code, getting explanations, quick help

**Example Use Cases**:
- "Explain how this authentication middleware works"
- "What's wrong with this function?"
- "How do I implement X feature?"

### Composer Mode (`Cmd/Ctrl + I`)

**Purpose**: Multi-file editing and code generation

**How to Use**:
- Press `Cmd/Ctrl + I` to open Composer
- Describe what you want to create or modify
- Agent can create/modify multiple files
- Review changes before accepting

**Example Use Cases**:
- "Create a REST API with user authentication: models, routes, middleware, and tests"
- "Refactor this module to use dependency injection"
- "Generate a complete React component with tests"

### Agent Mode (Available in Composer)

**Purpose**: Autonomous task completion with full capabilities

**How to Use**:
- Open Composer (`Cmd/Ctrl + I`)
- Enable Agent Mode (toggle in Composer interface)
- Provide a complex, multi-step task
- Agent breaks it down and executes autonomously

**Example Use Cases**:
- "Build a complete user management system with registration, login, profile management, password reset, and admin dashboard"
- "Refactor the entire authentication system to use JWT"
- "Create a full-stack feature: database models, API endpoints, frontend components, and tests"

## Configuration Files

### `.cursorrules` Setup

Create a `.cursorrules` file in your project root to guide agent behavior:

**Basic Example**:
```
You are an expert Python developer working on a FastAPI application.

Guidelines:
- Follow PEP 8 style guidelines
- Write comprehensive docstrings
- Include type hints
- Write tests using pytest
- Use async/await for database operations
```

**Comprehensive Example**:
```
You are an expert Python developer working on a FastAPI REST API application.

Project Context:
- Microservices architecture
- Async/await for all I/O operations
- Database: PostgreSQL with SQLAlchemy ORM
- Testing: pytest with async support

Guidelines:
- Follow PEP 8 strictly
- Write docstrings for all functions and classes
- Include type hints for all parameters and returns
- Use async/await for database operations
- Write tests for all new code using pytest
- Follow existing project structure and patterns
- Use dependency injection for database sessions
- Handle errors gracefully with proper HTTP status codes

Code Style:
- Maximum line length: 100 characters
- Use f-strings for string formatting
- Prefer list comprehensions when readable
- Use dataclasses for data models
- Use Pydantic for request/response models

Testing Requirements:
- All endpoints must have tests
- Test coverage above 80%
- Use fixtures for common test data
- Mock external services in tests
```

### Workspace Settings

Cursor.AI uses VS Code settings. Configure in `.vscode/settings.json`:

```json
{
  "files.autoSave": "afterDelay",
  "editor.formatOnSave": true,
  "python.defaultInterpreterPath": "./venv/bin/python"
}
```

## Using @-Mentions

### How @-Mentions Work

1. Type `@` in Chat, Composer, or Agent Mode
2. Start typing a filename, function name, or folder name
3. Select from autocomplete suggestions
4. Agent includes that file/function/folder in context

### Examples

**File Mention**:
```
@models/user.py - Include this file in context
```

**Function Mention**:
```
@authenticate_user - Reference this function
```

**Folder Mention**:
```
@tests/ - Include all files in tests directory
```

**In Prompts**:
```
Modify @routes/auth.py to add email validation
Refactor @authenticate_user to use JWT
Review all files in @api/ and add missing error handling
```

## Best Practices

1. **Start with Chat**: Use chat for questions and explanations
2. **Use Composer for Multi-file**: Create multiple files at once
3. **Use Agent Mode for Complex Tasks**: Let agent plan and execute
4. **Review Everything**: Always review AI-generated content
5. **Iterate**: Refine prompts based on results
6. **Document**: Keep notes on what works
7. **Configure `.cursorrules`**: Set up project-specific guidelines
8. **Use @-Mentions**: Guide agent attention to relevant files

## Troubleshooting

### Common Issues

**Agent not responding**:
- Check internet connection
- Verify account status and subscription
- Restart Cursor.AI
- Check if agent features are enabled

**Poor results**:
- Provide more specific prompts with context
- Use @-mentions to reference relevant files
- Update `.cursorrules` with better guidelines
- Break complex tasks into smaller ones

**Code errors**:
- Always review and test all generated code
- Agent may make mistakes - human review is essential
- Provide more context about existing patterns
- Use @-mentions to show examples

**Context issues**:
- Use @-mentions to focus on relevant files
- Don't try to include entire large codebase
- Work incrementally on smaller sections
- Use documentation to provide context

**Agent doesn't follow patterns**:
- Update `.cursorrules` with pattern examples
- Use @-mentions to reference similar code
- Explain patterns explicitly in prompts
- Provide examples of desired patterns

### Getting Help

1. **[Check Documentation](https://docs.cursor.com/)**: Official Cursor.AI documentation
2. **[Review Examples](https://github.com/search?q=cursor+ai)**: GitHub example projects
3. **[Community - r/cursor](https://www.reddit.com/r/cursor/)**: Reddit community discussions
4. **[Stack Overflow](https://stackoverflow.com/questions/tagged/cursor)**: Q&A platform
5. **[Cursor.AI Blog](https://cursor.com/blog)**: Latest updates and tips
6. **[Support](https://cursor.com/support)**: Contact Cursor.AI support if needed

## Verification Checklist

Before starting the course, verify:

- [ ] Cursor.AI installed and opens successfully
- [ ] Can access Chat mode (`Cmd/Ctrl + L`)
- [ ] Can access Composer mode (`Cmd/Ctrl + I`)
- [ ] Agent Mode available in Composer
- [ ] Can create and modify files
- [ ] Can use @-mentions
- [ ] Created `.cursorrules` file in project
- [ ] Understand difference between Chat, Composer, and Agent modes

## Next Steps

1. Complete Day 1 worksheet
2. Set up your project with `.cursorrules`
3. Practice using Chat, Composer, and Agent modes
4. Try your first agent task
5. Review Day 2 lesson on deep dive into agent features

---

**Ready to start?** Proceed to [Day 1 Lesson](../Day1-Lesson.md) and [Day 1 Worksheet](../Day1-Worksheet.md)!
