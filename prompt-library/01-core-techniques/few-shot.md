# Few-Shot Prompting

## Use Case

Use few-shot prompting when you want a specific style or format, when patterns are complex and hard to describe in words, or when examples clarify better than instructions. Provides 2-5 input-output examples to show the model the pattern to follow.

## Template

```
[Task description]

[Example 1]
Input: {example_1_input}
Output: {example_1_output}

[Example 2]
Input: {example_2_input}
Output: {example_2_output}

[New input]
Input: {user_input}
Output:
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {example_1_input} | First example input | "name=Alice age=30" |
| {example_1_output} | First example output | `{"name": "Alice", "age": 30}` |
| {example_2_input} | Second example input | "name=Bob age=25" |
| {example_2_output} | Second example output | `{"name": "Bob", "age": 25}` |
| {user_input} | The actual input to process | "name=Charlie age=35" |

## Example

**JSON conversion:**
```
Convert the input to JSON.

Input: name=Alice age=30
Output: {"name": "Alice", "age": 30}

Input: name=Bob age=25
Output: {"name": "Bob", "age": 25}

Input: name=Charlie age=35
Output:
```

**Translation:**
```
Translate these sentences to French:

English: Hello, how are you?
French: Bonjour, comment allez-vous?

English: I love programming.
French: J'adore la programmation.

English: The weather is nice today.
French:
```

## Tips / Best Practices

- Provide 2-5 examples
- Ensure examples are high quality
- Show variety in examples
- Keep examples consistent in format
- Leave the last output blank for the model to complete

## Source

- AI-Assisted-Programming-Workshop/Phase2-AI-ML-Fundamentals/02.04-Prompt-Engineering.ipynb
- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
