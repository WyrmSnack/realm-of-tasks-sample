# Day 2: Cursor.AI Agent Deep Dive

## Learning Objectives

By the end of this lesson, you will be able to:
- Understand Cursor.AI's interface modes (Chat, Composer, Agent) and when to use each
- Configure `.cursorrules` for effective agent behavior
- Leverage the @-mention system for context management
- Decompose complex tasks for agent execution
- Design effective prompts for Cursor.AI Agent
- Understand how Cursor.AI Agent works internally

## Overview

Today we dive deep into Cursor.AI's agent capabilities. You'll learn the actual interface modes, how to configure the agent through `.cursorrules`, how to manage context effectively, and how to design prompts that get the best results from the agent.

## Morning Session: Cursor.AI Interface Modes

### Cursor.AI Interface Modes

Cursor.AI provides three distinct interfaces, each optimized for different use cases:

**1. Chat Mode** (`Cmd/Ctrl + L`):
- **Purpose**: Interactive Q&A, code explanations, quick suggestions
- **Behavior**: Provides responses and code suggestions inline
- **Best For**: 
  - Understanding existing code
  - Getting explanations
  - Quick code snippets
  - Debugging help
- **Limitations**: Doesn't make changes, single-turn interactions
- **Example**: "Explain how this authentication middleware works" or "What's wrong with this function?"

**2. Composer Mode** (`Cmd/Ctrl + I`):
- **Purpose**: Multi-file editing and code generation
- **Behavior**: Can create and modify multiple files based on instructions
- **Best For**:
  - Creating new features across multiple files
  - Refactoring across codebase
  - Generating boilerplate code
  - Creating project structure
- **Capabilities**: File creation, modification, multi-file coordination
- **Example**: "Create a REST API with user authentication: models, routes, middleware, and tests"

**3. Agent Mode** (Available in Composer):
- **Purpose**: Autonomous task completion with full capabilities
- **Behavior**: 
  - Breaks down complex tasks into subtasks
  - Makes decisions about implementation
  - Creates/modifies files
  - Runs terminal commands
  - Executes code and tests
  - Asks for clarification when needed
- **Best For**:
  - Complex, multi-step tasks
  - Full feature implementation
  - End-to-end development workflows
  - Tasks requiring planning and execution
- **Example**: "Build a complete user management system with registration, login, profile management, password reset, and admin dashboard"

**4. Multi-Agent Modes** (Cursor 2.0+):
- **Sidebar Agent**: Agent runs in sidebar workspace, visible alongside your code
- **Background Agent**: Agent runs in background, doesn't block your work
- **Cloud Agent**: Agent runs in cloud, doesn't require constant local connection
- **Multiple Concurrent Agents**: Can run up to 8 agents simultaneously, each in isolated workspace
- **Best For**:
  - Parallel development on different features
  - Large projects with multiple components
  - Teams working on different parts simultaneously
  - Background tasks while you continue working

### Setting Up Multiple Agents (Cursor 2.0+)

**How to Launch Multiple Agents**:

1. **Launch First Agent**:
   - Open Composer (`Cmd/Ctrl + I`)
   - Enable Agent Mode
   - Provide task to first agent
   - Agent starts working in isolated workspace

2. **Launch Additional Agents**:
   - Open new Composer window or use sidebar
   - Enable Agent Mode
   - Provide different task to second agent
   - Second agent starts in separate isolated workspace
   - Repeat for up to 8 concurrent agents

3. **Agent Workspace Isolation**:
   - Each agent gets its own isolated copy of codebase
   - Uses Git worktrees or remote machines
   - No file conflicts between agents
   - Agents can work on same files simultaneously

4. **Monitoring Multiple Agents**:
   - View agent progress in sidebar
   - Check agent status and activity
   - Review agent outputs
   - Coordinate via shared documentation

**Example: Running Multiple Agents**:

```
Agent 1 (Sidebar): "Build user authentication system"
Agent 2 (Background): "Create product catalog API"
Agent 3 (Cloud): "Generate comprehensive test suite"
Agent 4 (Sidebar): "Build admin dashboard UI"

All working in parallel, each in isolated workspace!
```

**Agent Coordination**:
- Agents can coordinate via shared documentation (e.g., "Scratchpad")
- Use shared context files for coordination
- Review and merge agent outputs when complete
- No conflicts due to isolated workspaces

### Choosing the Right Interface

**Decision Framework**:
1. **Question/Explanation Needed?** → Use Chat
2. **Simple Multi-file Task?** → Use Composer
3. **Complex Task Requiring Planning?** → Use Agent Mode in Composer
4. **Multiple Tasks in Parallel?** → Use Multiple Agents (Cursor 2.0+)
5. **Background Task While Working?** → Use Background/Cloud Agent

**Workflow Pattern**:
- Start with Chat to understand requirements
- Use Composer for straightforward multi-file tasks
- Use Agent Mode for complex tasks that need planning and execution
- Use Multiple Agents for parallel development on different features/components
- Use Background/Cloud Agents for long-running tasks

### Cursor.AI Agent Capabilities and Limitations

**What the Agent CAN Do**:
- **File Operations**: Create, read, modify files
- **Terminal Commands**: Run shell commands, execute scripts
- **Code Execution**: Run code, execute tests
- **Codebase Understanding**: Index and understand entire project
- **Decision Making**: Choose implementation approaches
- **Task Planning**: Break down complex tasks
- **Multi-step Execution**: Work through sequential steps
- **Error Handling**: Detect and attempt to fix errors

**Multi-Agent Capabilities** (Cursor 2.0+):
- **Concurrent Agents**: Can run up to 8 agents simultaneously
- **Isolated Workspaces**: Each agent operates in its own isolated workspace
- **Parallel Processing**: True parallel execution without file conflicts
- **Agent Coordination**: Agents can coordinate via shared documentation/context
- **Agent Modes**: Sidebar Agent, Background Agent, Cloud Agent

**What Agents CANNOT Do**:
- **Persistent Memory Across Sessions**: Each session starts fresh (though it understands codebase)
- **Internet Access**: Cannot browse web or access external APIs (unless you configure it)
- **System-level Changes**: Limited system access for security
- **Work Without Human Oversight**: You review and approve changes

**Agent Behavior**:
- Agent will ask for clarification when instructions are unclear
- Agent will show you what it plans to do before making major changes
- Agent can be stopped or guided at any time
- Agent maintains context within a single session

## `.cursorrules` Configuration Deep Dive

### What is `.cursorrules`?

The `.cursorrules` file is a configuration file placed in your project root that guides how Cursor.AI Agent behaves in your project. It's written in plain text and tells the agent about your project's conventions, preferences, and requirements.

### Basic `.cursorrules` Structure

```
You are an expert [role] working on a [project type].

Guidelines:
- [Guideline 1]
- [Guideline 2]
- [Guideline 3]

Technology Stack:
- [Technology 1]
- [Technology 2]

Code Style:
- [Style rule 1]
- [Style rule 2]
```

### Comprehensive `.cursorrules` Example

```
You are an expert Python developer working on a FastAPI REST API application.

Project Context:
- This is a microservices architecture
- We use async/await for all I/O operations
- Database: PostgreSQL with SQLAlchemy ORM
- Testing: pytest with async support
- Documentation: OpenAPI/Swagger

Guidelines:
- Follow PEP 8 style guidelines strictly
- Write comprehensive docstrings for all functions and classes
- Include type hints for all function parameters and return values
- Use async/await for all database operations
- Write tests for all new code using pytest
- Follow the existing project structure and patterns
- Use dependency injection for database sessions
- Handle errors gracefully with proper HTTP status codes

Code Style:
- Maximum line length: 100 characters
- Use f-strings for string formatting
- Prefer list comprehensions over loops when readable
- Use dataclasses for data models
- Use Pydantic for request/response models

Testing Requirements:
- All endpoints must have tests
- Test coverage should be above 80%
- Use fixtures for common test data
- Mock external services in tests

Documentation:
- All public functions must have docstrings
- Include examples in docstrings for complex functions
- Update API documentation when adding endpoints
```

### Key Areas to Configure

**1. Role and Expertise**:
- Define the agent's role (developer, architect, etc.)
- Specify domain expertise
- Set experience level

**2. Technology Stack**:
- List technologies used
- Specify versions if important
- Mention frameworks and libraries

**3. Code Style**:
- Coding standards (PEP 8, Google Style, etc.)
- Formatting preferences
- Naming conventions
- Code organization patterns

**4. Architecture Patterns**:
- Design patterns to follow
- Architectural principles
- Project structure conventions

**5. Testing Requirements**:
- Testing frameworks
- Coverage expectations
- Testing patterns

**6. Documentation Standards**:
- Documentation requirements
- Comment standards
- README expectations

### Advanced `.cursorrules` Patterns

**Pattern 1: Technology-Specific Rules**:
```
When working with React:
- Use functional components with hooks
- Prefer TypeScript for type safety
- Use React Query for data fetching
- Follow component composition patterns
```

**Pattern 2: Project-Specific Patterns**:
```
When adding new features:
1. Create feature branch
2. Add models in models/
3. Add routes in routes/
4. Add tests in tests/
5. Update documentation
```

**Pattern 3: Quality Gates**:
```
Before completing any task:
- All tests must pass
- Code must be formatted with black
- No linter errors
- Documentation updated
```

## Context Management: @-Mentions and File Selection

### The @-Mention System

Cursor.AI uses an @-mention system to help you guide the agent's attention to specific parts of your codebase.

**How to Use @-Mentions**:
- Type `@` in Chat, Composer, or Agent Mode
- Start typing a filename, function name, or folder name
- Select from the autocomplete suggestions
- The agent will include that file/function/folder in its context

**Types of @-Mentions**:

**1. File Mentions** (`@filename.py`):
- References a specific file
- Agent includes that file in context
- Useful for: "Modify @user_service.py to add email validation"

**2. Function Mentions** (`@function_name`):
- References a specific function
- Agent finds and includes that function
- Useful for: "Refactor @authenticate_user to use JWT"

**3. Folder Mentions** (`@foldername/`):
- References an entire folder/directory
- Agent includes all files in that folder
- Useful for: "Review all files in @tests/ and add missing test cases"

**4. Code Mentions** (`@code`):
- References selected code
- Agent includes the selected code block
- Useful for: Select code, then ask "Explain this code"

### Context Window Management

**Understanding Context Limits**:
- Cursor.AI Agent has limits on how much context it can process
- Large codebases may exceed context window
- Agent automatically selects relevant files
- You can guide selection with @-mentions

**Strategies for Large Codebases**:

**1. Selective Context**:
- Use @-mentions to focus on relevant files
- Don't include entire codebase unless necessary
- Reference specific files for the task

**2. Incremental Approach**:
- Work on one module at a time
- Complete and commit before moving to next
- Agent maintains understanding of completed work

**3. Documentation**:
- Well-documented code helps agent understand without reading everything
- Clear architecture docs reduce need for full codebase context

### Codebase Indexing

**How Cursor.AI Indexes Your Codebase**:
1. **Automatic Indexing**: When you open a project, Cursor.AI indexes the structure
2. **Structure Analysis**: Understands file organization and relationships
3. **Dependency Mapping**: Maps imports, exports, and dependencies
4. **Pattern Recognition**: Identifies coding patterns and conventions
5. **Semantic Understanding**: Understands code meaning, not just syntax

**What Gets Indexed**:
- File structure and organization
- Code relationships (imports, exports)
- Function and class definitions
- Documentation and comments
- Configuration files

## Afternoon Session: Effective Prompting and Task Decomposition

### Effective Prompting for Cursor.AI Agent

**Prompt Structure**:

**1. Context Section**:
```
Context:
- Project: [What kind of project]
- Current state: [What exists]
- Related files: @file1.py, @file2.py
- Patterns: [Existing patterns to follow]
```

**2. Task Section**:
```
Task: [Clear, specific task]
- Goal: [What to achieve]
- Constraints: [Limitations or requirements]
- Requirements: [Must-haves]
```

**3. Success Criteria**:
```
Success Criteria:
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3
```

**Example: Well-Structured Prompt**:
```
Context:
- Project: FastAPI REST API
- Existing: User model in @models/user.py, database setup in @database.py
- Pattern: Follow existing endpoint structure in @routes/auth.py

Task: Create user profile management endpoints
- Goal: Add GET, PUT, DELETE endpoints for user profiles
- Constraints: 
  - Use existing authentication middleware
  - Follow REST conventions
  - Use async/await
- Requirements:
  - Include input validation
  - Add error handling
  - Write comprehensive tests
  - Update API documentation

Success Criteria:
- [ ] GET /api/users/{id} returns user profile
- [ ] PUT /api/users/{id} updates user profile
- [ ] DELETE /api/users/{id} deletes user account
- [ ] All endpoints have tests
- [ ] Documentation updated
```

### Prompting Best Practices

**1. Be Specific**:
- ❌ "Add authentication"
- ✅ "Create JWT-based authentication with login, logout, and token refresh endpoints"

**2. Provide Context**:
- Use @-mentions to reference relevant files
- Explain existing patterns
- Describe project structure

**3. Set Clear Goals**:
- Define what success looks like
- Specify requirements and constraints
- Include acceptance criteria

**4. Break Down Complex Tasks**:
- Large tasks into smaller, focused tasks
- Each task should be clear and achievable
- Sequence tasks logically

**5. Iterate and Refine**:
- Start with high-level goal
- Refine based on agent output
- Provide feedback to improve results

### Task Decomposition Strategies

**Why Decompose Tasks?**:
- Agent works better on focused, specific tasks
- Easier to validate and review
- Better error handling
- Clearer progress tracking
- More predictable results

**Decomposition Patterns**:

**1. Functional Decomposition**:
- Break by functionality
- Each subtask is a feature/function
- Example: Auth → User Management → Content → API

**2. Layer Decomposition**:
- Break by architectural layers
- Frontend → Backend → Database
- Example: UI → API → Data → Tests

**3. Sequential Decomposition**:
- Break by execution order
- Setup → Implementation → Testing → Documentation
- Example: Setup → Code → Test → Deploy

**4. Component Decomposition**:
- Break by components
- Each component independently
- Example: Component A, Component B, Component C

### Cursor.AI Agent Internals: How It Works

**Planning Phase**:
1. Agent analyzes your prompt
2. Understands codebase context (via indexing and @-mentions)
3. Breaks down task into subtasks
4. Creates execution plan
5. Shows you the plan (in Agent Mode)

**Execution Phase**:
1. Agent executes subtasks sequentially
2. Makes decisions about implementation
3. Creates/modifies files as needed
4. Runs commands and tests
5. Handles errors and retries

**Tool Use**:
- **File Operations**: Read, create, modify files
- **Terminal**: Run shell commands
- **Code Execution**: Run code and tests
- **Codebase Search**: Find relevant code
- **Context Retrieval**: Access related files

**Error Handling**:
- Agent detects errors (syntax, runtime, test failures)
- Attempts to fix errors automatically
- Asks for help if it can't resolve
- Reports errors clearly

**Decision Making**:
- Agent makes decisions based on:
  - Your instructions
  - `.cursorrules` configuration
  - Existing codebase patterns
  - Best practices for the technology stack

## Agent Workflow Patterns

**Pattern 1: Feature Development Workflow**
1. Analyze requirements and existing code
2. Design implementation approach
3. Create/modify files
4. Write tests
5. Update documentation
6. Validate and refine

**Pattern 2: Refactoring Workflow**
1. Analyze current code structure
2. Identify refactoring opportunities
3. Plan refactoring approach
4. Execute refactoring
5. Update tests
6. Verify functionality maintained

**Pattern 3: Bug Fix Workflow**
1. Reproduce issue
2. Identify root cause
3. Design fix
4. Implement fix
5. Add regression test
6. Verify fix works

**Pattern 4: Integration Workflow**
1. Understand integration requirements
2. Analyze existing systems
3. Design integration approach
4. Implement integration
5. Test integration
6. Document integration

## Key Concepts and Best Practices

### Agent Configuration Best Practices

**1. Start with Clear `.cursorrules`**:
- Define project context clearly
- Specify coding standards
- Set quality requirements
- Document patterns and conventions

**2. Provide Rich Context**:
- Use @-mentions to guide attention
- Explain existing patterns
- Reference similar implementations
- Share architectural decisions

**3. Be Specific in Prompts**:
- Clear, detailed instructions
- Define success criteria
- Specify constraints
- Include examples when helpful

**4. Iterate and Refine**:
- Start with high-level goals
- Refine based on results
- Provide feedback
- Break large tasks into smaller ones

**5. Always Review**:
- Never skip code review
- Test agent output
- Validate changes
- Verify quality

### Common Pitfalls

**Pitfall 1: Vague Instructions**
- Problem: Agent doesn't understand what you want
- Solution: Be specific, provide context, use @-mentions

**Pitfall 2: Insufficient Context**
- Problem: Agent doesn't understand existing patterns
- Solution: Use @-mentions, provide examples, update `.cursorrules`

**Pitfall 3: No Validation**
- Problem: Agent output has issues
- Solution: Always test and review agent-generated code

**Pitfall 4: Task Too Complex**
- Problem: Agent struggles with large, vague tasks
- Solution: Break into smaller, focused subtasks

**Pitfall 5: Ignoring `.cursorrules`**
- Problem: Agent doesn't follow project conventions
- Solution: Keep `.cursorrules` updated and comprehensive

## Troubleshooting Common Issues

**Issue: Agent creates code that doesn't match project style**
- Solution: Update `.cursorrules` with style guidelines, use @-mentions to show examples

**Issue: Agent doesn't understand existing patterns**
- Solution: Use @-mentions to reference similar code, explain patterns in prompt

**Issue: Agent makes too many changes at once**
- Solution: Break task into smaller subtasks, be more specific in instructions

**Issue: Agent doesn't run tests**
- Solution: Explicitly ask agent to run tests, include in success criteria

**Issue: Agent gets stuck or confused**
- Solution: Provide more context, break task down further, clarify instructions

## Resources and Next Steps

### Essential Resources

**Cursor.AI Documentation**:
- **[Agent Overview](https://docs.cursor.com/agent/overview)**: Complete agent capabilities guide
- **[Composer Guide](https://docs.cursor.com/composer)**: Multi-file editing and code generation
- **[Agent Modes](https://docs.cursor.com/agent/modes)**: Understanding different agent modes
- **[Multi-Agent Support](https://cursor.com/changelog/2-0)**: Cursor 2.0 multi-agent features
- **[Context Management](https://docs.cursor.com/getting-started/concepts)**: Codebase context and @-mentions

**Best Practices**:
- **[Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)**: OpenAI's prompt engineering best practices
- **[Prompt Engineering Patterns](https://www.promptingguide.ai/)**: Comprehensive prompt engineering resource
- **[Cursor.AI Best Practices](https://docs.cursor.com/best-practices)**: Official best practices guide
- **[Effective Prompting Strategies](https://cursor.com/blog)**: Cursor.AI blog articles on prompting

**Additional Learning**:
- **[Cursor Learn - Agents](https://cursor.com/learn/agents)**: Interactive learning path
- **[r/cursor Community](https://www.reddit.com/r/cursor/)**: Community tips and examples
- **[Git Documentation](https://git-scm.com/doc)**: Version control fundamentals

### Today's Deliverables

1. **Configured `.cursorrules`**:
   - Project-specific configuration created
   - Guidelines and patterns defined
   - Testing and documentation requirements set

2. **Agent Task Execution**:
   - Complex task decomposed
   - Effective prompt designed
   - Task executed successfully
   - Results validated

### Preparation for Day 3

- Review context management concepts
- Practice using @-mentions
- Experiment with different prompt structures
- Explore codebase indexing features

## Summary and Key Takeaways

**Today you learned**:
- Cursor.AI's three interface modes: Chat, Composer, and Agent
- How to configure `.cursorrules` for effective agent behavior
- How to use @-mentions for context management
- How to design effective prompts
- How Cursor.AI Agent works internally
- Best practices for agent configuration

**Key principles to remember**:
1. Choose the right interface mode for your task
2. Configure `.cursorrules` comprehensively
3. Use @-mentions to guide agent attention
4. Provide rich context and clear instructions
5. Always review and validate agent output

**Next steps**:
- Complete Day 2 worksheet
- Configure your `.cursorrules` file
- Execute a complex agent task
- Prepare for Day 3 on shared context management

---

**Excellent progress!** You've mastered Cursor.AI agent configuration and prompting. Tomorrow, we'll focus on advanced context management and working with large codebases.
