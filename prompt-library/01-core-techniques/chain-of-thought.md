# Chain-of-Thought Prompting

## Use Case

Use chain-of-thought when the task requires multi-step reasoning, complex logic, or when you want to see the model's reasoning process. Asking for step-by-step thinking before the final answer improves accuracy on arithmetic, logic, and planning tasks.

## Template

```
Solve the problem step by step. Then give the final answer.

Problem: {problem}

Think step by step:
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {problem} | The problem or question to solve | "What is 15% of 80?" |

## Example

```
Solve the problem step by step. Then give the final answer.

Problem: What is 15% of 80?

Think step by step:
1. 15% = 15/100 = 0.15
2. 0.15 * 80 = 12

Final answer: 12
```

**For a new problem:**
```
Solve the problem step by step. Then give the final answer.

Problem: What is 20% of 50?

Think step by step:
```

## Extended Template (Complex Tasks)

```
Task: {task_description}

Let's think step by step:
1. First, {step_1_guidance}
2. Then, {step_2_guidance}
3. Finally, {step_3_guidance}

Now implement:
{implementation_request}
```

## Tips / Best Practices

- Explicitly ask for "step by step" or "think through this"
- Provide a reasoning structure for complex tasks
- Use for arithmetic, logic, debugging, and architecture decisions
- Combine with other techniques (e.g., few-shot) for consistency

## Source

- AI-Assisted-Programming-Workshop/Phase2-AI-ML-Fundamentals/02.04-Prompt-Engineering.ipynb
- AI-Enabled-Software-Engineering/Prerequisites/Generative-AI-Essentials-Study-Notes.md
