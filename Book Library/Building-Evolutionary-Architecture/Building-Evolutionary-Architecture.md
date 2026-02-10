# Building Evolutionary Architectures

## Synopsis

Building Evolutionary Architectures, 2nd Edition: Automated Software Governance by Neal Ford, Rebecca Parsons, Patrick Kua, and Pramod Sadalage is a guide to creating software architectures that can evolve incrementally without significant rewrites. The book introduces the concept of evolutionary architecture, which uses fitness functions to guide architectural decisions and prevent degradation. It covers architectural governance, incremental change, data evolution, and practical patterns for building systems that can adapt to changing requirements while maintaining architectural integrity.

## Table of Contents

**Foreword to the First Edition**  ix

**Foreword to the Second Edition**  xi

**Preface**  xiii

**PART I. MECHANICS**

**1. Evolving Software Architecture**  1
- The Challenges of Evolving Software  1
- Evolutionary Architecture  5
- Guided Change  5
- Incremental Change  6
- Multiple Architectural Dimensions  6
- How Is Long-Term Planning Possible When Everything Changes All the Time?  9
- Once I've Built an Architecture, How Can I Prevent It from Degrading Over Time?  10
- Why Evolutionary?  11
- Summary  12

**2. Fitness Functions**  13
- What Is a Fitness Function?  14
- Categories  18
- Scope: Atomic Versus Holistic  18
- Cadence: Triggered Versus Continual Versus Temporal  19
- Case Study: Triggered or Continuous?  21
- Result: Static Versus Dynamic  23
- Invocation: Automated Versus Manual  23
- Proactivity: Intentional Versus Emergent  24
- Coverage: Domain-Specific Fitness Functions?  24
- Who Writes Fitness Functions?  25
- Where Is My Fitness Function Testing Framework?  25
- Outcomes Versus Implementations  26
- Summary  28

**3. Engineering Incremental Change**  29
- Incremental Change  29
- Deployment Pipelines  32
- Case Study: Adding Fitness Functions to Penultimate Widgets' Invoicing Service  36
- Case Study: Validating API Consistency in an Automated Build  39
- Summary  42

**4. Automating Architectural Governance**  43
- Fitness Functions as Architectural Governance  43
- Code-Based Fitness Functions  45
- Afferent and Efferent Coupling  46
- Abstractness, Instability, and Distance from the Main Sequence  48
- Directionality of Imports  52
- Cyclomatic Complexity and "Herding" Governance  53
- Turnkey Tools  55
- Legality of Open Source Libraries  55
- A11y and Other Supported Architecture Characteristics  56
- ArchUnit  56
- Linters for Code Governance  62
- Case Study: Availability Fitness Function  62
- Case Study: Load-Testing Along with Canary Releases  63
- Case Study: What to Port?  64
- Fitness Functions You're Already Using  65
- Integration Architecture  66
- Communication Governance in Microservices  66
- Case Study: Choosing How to Implement a Fitness Function  69
- DevOps  71
- Enterprise Architecture  73
- Case Study: Architectural Restructuring While Deploying 60 Times per Day  76
- Fidelity Fitness Functions  78
- Fitness Functions as a Checklist, Not a Stick  78
- Documenting Fitness Functions  79
- Summary  82

**PART II. STRUCTURE**

**5. Evolutionary Architecture Topologies**  85
- Evolvable Architecture Structure  85
- Connascence  85
- Connascence Intersection with Bounded Context  90
- Architectural Quanta and Granularity  91
- Independently Deployable  92
- High Functional Cohesion  93
- High Static Coupling  94
- Dynamic Quantum Coupling  100
- Contracts  103
- Case Study: Microservices as an Evolutionary Architecture  107
- Reuse Patterns  112
- Effective Reuse = Abstraction + Low Volatility  113
- Sidecars and Service Mesh: Orthogonal Operational Coupling  114
- Data Mesh: Orthogonal Data Coupling  119
- Summary  123

**6. Evolutionary Data**  125
- Evolutionary Database Design  125
- Evolving Schemas  126
- Shared Database Integration  128
- Inappropriate Data Entanglement  132
- Two-Phase Commit Transactions  133
- Age and Quality of Data  134
- Case Study: Evolving Penultimate Widgets' Routing  135
- From Native to Fitness Function  137
- Referential Integrity  137
- Data Duplication  138
- Replacing Triggers and Stored Procedures  140
- Case Study: Evolving from Relational to Nonrelational  142
- Summary  143

**PART III. IMPACT**

**7. Building Evolvable Architectures**  147
- Principles of Evolutionary Architecture  147
- Last Responsible Moment  147
- Architect and Develop for Evolvability  148
- Postel's Law  148
- Architect for Testability  149
- Conway's Law  149
- Mechanics  149
  - Step 1: Identify Dimensions Affected by Evolution  150
  - Step 2: Define Fitness Function(s) for Each Dimension  150
  - Step 3: Use Deployment Pipelines to Automate Fitness Functions  150
- Greenfield Projects  151
- Retrofitting Existing Architectures  151
  - Appropriate Coupling and Cohesion  151
  - COTS Implications  153
- Migrating Architectures  154
  - Migration Steps  155
  - Evolving Module Interactions  158
- Guidelines for Building Evolutionary Architectures  162
  - Remove Needless Variability  162
  - Make Decisions Reversible  164
  - Prefer Evolvable over Predictable  165
  - Build Anticorruption Layers  165
  - Build Sacrificial Architectures  167
  - Mitigate External Change  169
  - Updating Libraries Versus Frameworks  170
  - Version Services Internally  171
- Case Study: Evolving Penultimate Widgets' Ratings  172
- Fitness Function-Driven Architecture  174
- Summary  175

**8. Evolutionary Architecture Pitfalls and Antipatterns**  177
- Technical Architecture  177
- Antipattern: Last 10% Trap and Low Code/No Code  177
- Case Study: Reuse at Penultimate Widgets  178
- Antipattern: Vendor King  179
- Pitfall: Leaky Abstractions  181
- Pitfall: Resume-Driven Development  183
- Incremental Change  184
- Antipattern: Inappropriate Governance  184
- Case Study: "Just Enough" Governance at Penultimate Widgets  186
- Pitfall: Lack of Speed to Release  186
- Business Concerns  188
- Pitfall: Product Customization  188
- Antipattern: Reporting Atop the System of Record  189
- Pitfall: Excessively Long Planning Horizons  190
- Summary  191

**9. Putting Evolutionary Architecture into Practice**  193
- Organizational Factors  193
- Don't Fight Conway's Law  193
- Culture  204
- Culture of Experimentation  205
- CFO and Budgeting  207
- The Business Case  208
- Hypothesis- and Data-Driven Development  208
- Fitness Functions as Experimental Media  210
- Building Enterprise Fitness Functions  215
- Case Study: Zero-Day Security Vulnerability  216
- Carving Out Bounded Contexts Within Existing Integration Architecture  217
- Where Do You Start?  220
  - Low-Hanging Fruit  220
  - Highest Value First  221
  - Testing  221
  - Infrastructure  222
- Case Study: Enterprise Architecture at Penultimate Widgets  223
- Future State?  223
  - Fitness Functions Using AI  224
  - Generative Testing  224
- Why (or Why Not)?  224
  - Why Should a Company Decide to Build an Evolutionary Architecture?  224
  - Why Would a Company Choose Not to Build an Evolutionary Architecture?  227
- Summary  229

**Index**  231
