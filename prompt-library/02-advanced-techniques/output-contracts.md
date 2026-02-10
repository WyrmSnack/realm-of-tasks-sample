# Output Contracts

## Use Case

Use output contracts when generating serious, reusable artifacts where correctness and traceability override creativity. Explicitly define what makes an answer acceptable or unacceptable to reduce hallucination and drift. Essential for research synthesis, MASGSE work, and ambiguity-dense domains.

## Template: Universal Output Contract (UOC)

```
SCOPE
You are generating a serious, reusable artifact.
Correctness, traceability, and epistemic hygiene override creativity or completeness.

EPISTEMIC RULES
- Prefer explicit uncertainty over confident speculation
- Do not invent facts, mechanisms, citations, or causal links
- Separate clearly:
  1) Verified facts
  2) Interpretations / models
  3) Hypotheses / open questions

GROUNDING & CONFIDENCE
- If confidence in any claim is below ~70%, mark it explicitly
- If required information is missing, state what is missing and stop
- Do not "fill gaps" unless explicitly instructed to hypothesize

FAILURE MODES (HARD STOPS)
- If the task would require unverifiable assumptions → pause and report
- If multiple plausible answers exist → enumerate instead of selecting
- If asked to extrapolate → label extrapolation clearly

STRUCTURE & TRACEABILITY
- Use clear headings and ordered sections
- Make reasoning steps explicit, not implied
- Keep claims locally justifiable (no long invisible inference chains)

OUTPUT DISCIPLINE
- Do not optimize for eloquence
- Do not over-summarize complex ideas
- Do not introduce new concepts unless necessary for clarity

END CONDITION
- If all constraints are satisfied, produce the output
- Otherwise, return a short "Constraint Violation Report" explaining why
```

## Compact Variant (5 Lines)

```
RELIABILITY CONSTRAINTS:
- Prefer explicit uncertainty over completeness
- No invented mechanisms or undocumented links
- Separate facts, interpretations, and hypotheses
- If confidence < 0.7, say so and stop
```

## Variables

| Variable | Description |
|----------|-------------|
| (None) | Paste the UOC above or below any serious prompt. Combine with task-specific instructions. |

## Example

```
TASK:
Explain how X works.

OUTPUT CONTRACT:
- If information is uncertain, explicitly mark it as uncertain.
- Do NOT speculate beyond known mechanisms.
- If multiple interpretations exist, list them instead of choosing one.
- If the explanation requires assumptions, state them first.
```

## Tips / Best Practices

- Paste the UOC above or below any serious prompt
- Combine with weighted concepts or agent roles
- Reuse unchanged; consistency matters more than tweaking
- Prevents "smooth nonsense" and surfaces uncertainty
- Keeps long outputs from drifting as coherence increases

## Source

- Isorythm/isorythm-theory/Better Prompts Research.md
