# Weighted Concepts

## Use Case

Use weighted concepts when you need to control emphasis, priority, or dominance of ideas in the output. LLMs don't natively interpret symbols like `::100`; you must declare how weights work. Effective for controlling tone, structure, and focus across long outputs.

## Template: Explicit Weighting Instruction

```
Interpret weights as priority. Terms with higher weights dominate tone, structure, imagery, and emphasis.

WEIGHTED CONCEPTS:
- {concept_1} (weight: {weight_1}) — {role_1}
- {concept_2} (weight: {weight_2}) — {role_2}
- {concept_3} (weight: {weight_3}) — {role_3}
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {concept_1} | Primary concept | "Banana" |
| {weight_1} | Numeric weight (higher = more dominant) | 100 |
| {role_1} | How it should be used | "core subject, dominates all interpretation" |
| {concept_2} | Secondary concept | "Monkey" |
| {weight_2} | Lower weight | 20 |
| {role_2} | Supporting role | "contextual flavor only if it supports primary" |

## Example

**Structured schema (recommended):**
```
WEIGHTED CONCEPTS:
- Banana (weight: 100) — core subject, dominates all interpretation
- Monkey (weight: 20) — contextual flavor only if it supports Banana
- Jungle (weight: 5) — background only, minimal presence
```

**Natural-language dominance:**
```
PRIMARY CONCEPT (overrides all others): Banana
SECONDARY SUPPORTING CONCEPTS: Monkey, Jungle
```

**Symbol-based (with instruction):**
```
Interpret ::N as a priority weight. Terms with higher weights dominate tone, structure, imagery, and emphasis.

Banana::100
Monkey::20
Jungle::5
```

## What Does NOT Work

- Assuming `::100` magically changes internal attention
- Using weights without telling the model what they mean
- Expecting numeric precision (model won't compute ratios)

## Tips / Best Practices

- Always declare the rule for weights
- Use structured schema for consistency across long outputs
- Natural-language dominance is equally strong and more readable
- Repetition works but is crude; explicit weights are better

## Source

- Isorythm/isorythm-theory/Better Prompts Research.md
