# Context Management (@-Mentions)

## Use Case

Use @-mentions in Cursor to inject file, function, or folder context into your prompt. Selective context improves relevance and reduces noise. Choose the right scope for your task.

## Template: File Mention

```
Modify @{file_path} to {task}
```

## Template: Function Mention

```
Refactor @{function_name} to {task}
```

## Template: Folder Mention

```
Review all files in @{folder_path} and {task}
```

## Template: Multiple Mentions

```
Update @{file_1} and @{file_2} to {task}
```

## Template: Selective Context (Recommended)

```
Context:
- Related: @{file_1}, @{file_2}
- Pattern: @{example_file}

Task: {task_description}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {file_path} | Path to file | routes/auth.py |
| {function_name} | Function to target | authenticate_user |
| {folder_path} | Folder to scope | api/ |
| {file_1}, {file_2} | Multiple files | models/user.py, routes/user.py |
| {example_file} | Pattern reference | examples/user-pattern.py |
| {task} | What to do | "add email validation" |

## Examples

**File mention:**
```
Modify @routes/auth.py to add email validation
```

**Function mention:**
```
Refactor @authenticate_user to use JWT
```

**Folder mention:**
```
Review all files in @api/ and add error handling
```

**Multiple mentions:**
```
Update @models/user.py and @routes/user.py to add profile picture support
```

**Selective context (good):**
```
Context:
- Related: @models/user.py, @routes/user.py
- Pattern: @examples/user-pattern.py

Task: Add profile picture field and upload endpoint
```

**Too much context (bad):**
```
Context: Include entire codebase
```

## Tips / Best Practices

- Be selective: 2–4 relevant files usually enough
- Use @ for exact file references
- Reference patterns with @example_file
- Avoid "include entire codebase"
- Match context scope to task (file vs folder vs multi-file)

## Source

- AI-Agents-Workshop-Class/Resources/Prompt-Engineering-Guide.md
