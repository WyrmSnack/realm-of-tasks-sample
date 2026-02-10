# Debugging

## Use Case

Use when you have an error and need help understanding, fixing, and preventing it. Provide the error message and code block. The structured prompt guides the AI through understand → root cause → fix → prevention.

## Template

```
This code has an error: {error_message}

Code:
{code_block}

Help me:
1. Understand the error
2. Find the root cause
3. Fix it
4. Prevent it in the future
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {error_message} | Full error message/traceback | "TypeError: 'NoneType' object is not subscriptable" |
| {code_block} | Code that produces the error | Paste the relevant code |

## Example

```
This code has an error: TypeError: 'NoneType' object is not subscriptable

Code:
def get_user_tasks(user_id):
    user = db.query(User).filter(User.id == user_id).first()
    return user['tasks']

Help me:
1. Understand the error
2. Find the root cause
3. Fix it
4. Prevent it in the future
```

**With context:**
```
In a FastAPI application handling user authentication, this endpoint is returning 500 errors when users with special characters in their email try to log in.

Error: UnicodeEncodeError: 'ascii' codec can't encode character...

Code:
[code block]

Help me:
1. Understand the error
2. Find the root cause
3. Fix it
4. Prevent it in the future
```

## Extended Template (With Context)

```
Context: {context_description}

This code has an error: {error_message}

Code:
{code_block}

Help me:
1. Understand the error
2. Find the root cause
3. Fix it
4. Prevent it in the future
```

## Tips / Best Practices

- Include the full error message and traceback
- Provide enough code context (surrounding function, imports)
- Add application context when relevant (framework, environment)
- Request "prevent in the future" for defensive patterns
- Use @-mentions in Cursor to include file context

## Source

- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
