# Design & Architecture

## Use Case

Use these prompts during the Design phase for architecture design, system diagrams, and trade-off analysis. Provide clear requirements and constraints. Request multiple options with trade-offs when appropriate.

## Template: Architecture Design

```
Design a system architecture for: {problem}
Tech stack: {tech_stack}
Requirements: {requirements}

Include: components, data flow, technology choices, trade-offs
Output as Mermaid diagram and written description.
```

## Template: Diagram Generation

```
Create a Mermaid {diagram_type} showing: {what_to_show}
Include: {key_elements}
Output as Mermaid code.
```

## Template: Trade-off Analysis

```
Compare {option_a} vs {option_b} for: {system}
Consider: {criteria}
Provide pros/cons and recommendation.
```

## Variables

| Variable | Description | Example |
|----------|-------------|---------|
| {problem} | System or problem to design | "e-commerce platform" |
| {tech_stack} | Technologies to use | "Python, FastAPI, PostgreSQL, React" |
| {requirements} | Key requirements | "10K req/s, multi-tenant, payment gateways" |
| {diagram_type} | Type of diagram | "sequence", "flowchart", "erDiagram" |
| {what_to_show} | What the diagram should show | "user auth flow" |
| {key_elements} | Elements to include | "User, Auth Service, Database" |

## Example

```
Design a system architecture for an e-commerce platform.
Tech stack: Python, FastAPI, PostgreSQL, React
Requirements:
- Handle 10K requests/second
- Support multiple payment gateways
- Need to scale independently

Include: components, data flow, technology choices, trade-offs
Output as Mermaid diagram and written description.
```

```
Create a Mermaid sequence diagram showing: user authentication flow
Include: User, Auth Service, Database, Token validation
Output as Mermaid code.
```

## Tips / Best Practices

- Provide clear requirements and constraints
- Request multiple options with trade-offs
- Ask for diagrams and visualizations
- Validate against team capabilities
- Consider scalability, complexity, team size, deployment

## Source

- Digital-ToolBox/Data-Engineering-Vault/Workflows/Prompt Engineering for SDLC Phases.md
- Digital-ToolBox/Data-Engineering-Vault/Concepts/Prompt Engineering Patterns.md
- AI-Enabled-Software-Engineering/Resources/Prompt-Engineering-Quick-Reference.md
