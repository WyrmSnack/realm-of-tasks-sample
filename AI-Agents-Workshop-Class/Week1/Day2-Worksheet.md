# Day 2 Worksheet: Cursor.AI Agent Deep Dive

**Estimated Time**: 3-4 hours  
**Focus**: Agent modes, permissions, multi-file context, task decomposition, workflow patterns

---

## Learning Objectives

By the end of this worksheet, you will be able to:
- Configure Cursor.AI agent modes and permissions
- Understand and leverage multi-file context
- Decompose complex tasks for agent execution
- Design effective agent workflow patterns
- Configure agents for specific development tasks

---

## Pre-Activity: Agent Mode Exploration

### Activity 1: Understand Agent Modes

**Research and document**:

1. **Autonomous Mode**:
   - When to use: _______________________________________________________________________
   - Benefits: _______________________________________________________________________
   - Risks: _______________________________________________________________________

2. **Interactive Mode**:
   - When to use: _______________________________________________________________________
   - Benefits: _______________________________________________________________________
   - Trade-offs: _______________________________________________________________________

3. **Read-Only Mode**:
   - When to use: _______________________________________________________________________
   - Benefits: _______________________________________________________________________
   - Limitations: _______________________________________________________________________

---

## Activity 2: Configure Agent Settings

### Step 1: Set Up Agent Configuration

**Update `.cursorrules` file**:

```markdown
# Agent Configuration for [Your Project]

## Agent Mode
Default: [Autonomous/Interactive/Read-Only]
Complex tasks: Interactive
Simple tasks: Autonomous
Exploration: Read-Only

## Permissions
File Operations:
- Read: Always
- Create: [Yes/No]
- Modify: [Yes/No]
- Delete: [No]

Code Execution:
- Run tests: [Yes/No]
- Execute scripts: [No]
- Install packages: [No]

Git Operations:
- Read: Always
- Create branches: [Yes/No]
- Commit: [No]
- Push: [No]

## Context Scope
- Default: Project-level
- Large changes: Full codebase
- Small changes: Module-level

## Quality Standards
- Follow existing patterns
- Write tests for new code
- Document changes
- Maintain code style
```

**Your Configuration**:
- [ ] .cursorrules updated
- [ ] Agent mode selected
- [ ] Permissions configured
- [ ] Context scope defined
- [ ] Committed to repository

### Step 2: Test Agent Modes

**Test Read-Only Mode**:

**Task**: "Analyze the current project structure and suggest improvements"

**Agent Output**:
_______________________________________________________________________
_______________________________________________________________________

**Observations**:
- [ ] Agent analyzed without making changes
- [ ] Suggestions were relevant
- [ ] Agent understood project structure

**Test Interactive Mode**:

**Task**: "Refactor the calculator module to use classes instead of functions"

**Agent Behavior**:
- [ ] Agent asked for confirmation
- [ ] Agent explained approach
- [ ] Changes were controlled

**Test Autonomous Mode** (if comfortable):

**Task**: "Add docstrings to all functions in calculator.py"

**Agent Behavior**:
- [ ] Agent made changes directly
- [ ] Changes were appropriate
- [ ] Code quality maintained

---

## Activity 3: Multi-File Context Exercise

### Task: Multi-File Feature Implementation

**Use agent to implement a feature across multiple files**:

**Feature**: Add user profile management to a simple web app

**Files to create/modify**:
1. `models/user.py` - User model
2. `routes/users.py` - User routes
3. `templates/profile.html` - Profile template
4. `tests/test_users.py` - User tests

**Agent Prompt**:
```
Context:
- Project: Simple web application
- Framework: [Your framework]
- Existing patterns: [Describe existing patterns]
- Related files: [List any existing related files]

Task: Implement user profile management
- Create user model with profile fields
- Create routes for profile CRUD operations
- Create profile template/view
- Write tests for all functionality
- Follow existing project patterns

Success Criteria:
- [ ] User model created
- [ ] Routes work correctly
- [ ] Template displays properly
- [ ] Tests pass
- [ ] Documentation complete
```

**Agent Execution**:
- [ ] Agent created multiple files
- [ ] Agent maintained consistency
- [ ] Agent followed patterns
- [ ] Agent handled dependencies

**Review Agent Output**:

**Files Created/Modified**:
1. _______________________________________________________________________
2. _______________________________________________________________________
3. _______________________________________________________________________
4. _______________________________________________________________________

**Consistency Check**:
- [ ] Style consistent across files
- [ ] Patterns followed
- [ ] Dependencies correct
- [ ] Architecture respected

**Issues Found**:
_______________________________________________________________________
_______________________________________________________________________

**Resolutions**:
_______________________________________________________________________
_______________________________________________________________________

**Save to**: Your project repository

---

## Activity 4: Task Decomposition

### Decompose Complex Task

**Complex Task**: "Build a complete blog system with authentication"

**Break down into subtasks**:

**Subtasks**:
1. _______________________________________________________________________
2. _______________________________________________________________________
3. _______________________________________________________________________
4. _______________________________________________________________________
5. _______________________________________________________________________

**Dependencies**:
- Task 2 depends on: _______________________________________________________________________
- Task 3 depends on: _______________________________________________________________________
- Task 4 depends on: _______________________________________________________________________

**Sequence**:
1. _______________________________________________________________________
2. _______________________________________________________________________
3. _______________________________________________________________________
4. _______________________________________________________________________
5. _______________________________________________________________________

**Success Criteria for Each Subtask**:
- Subtask 1: _______________________________________________________________________
- Subtask 2: _______________________________________________________________________
- Subtask 3: _______________________________________________________________________

**Create Task Breakdown Document**:

**File**: `docs/task-breakdown-blog-system.md`

```markdown
# Task Breakdown: Blog System

## Main Task
Build a complete blog system with authentication

## Subtasks

### 1. [Subtask Name]
- Description: [Description]
- Dependencies: [None/List]
- Success Criteria: [Criteria]
- Agent Assignment: [Which agent/agent type]

[Continue for all subtasks...]

## Execution Sequence
1. [First task]
2. [Second task]
...

## Coordination Points
- [When agents need to coordinate]
- [Merge points]
- [Validation checkpoints]
```

- [ ] Task breakdown created
- [ ] Subtasks defined
- [ ] Dependencies mapped
- [ ] Sequence determined
- [ ] Saved to repository

---

## Activity 5: Agent Workflow Pattern

### Design Agent Workflow

**Choose a workflow pattern and implement it**:

**Pattern Selected**: [Sequential/Parallel/Hierarchical/Iterative]

**Workflow Design**:

```markdown
# Agent Workflow: [Workflow Name]

## Pattern
[Pattern type and description]

## Steps
1. [Step 1]
   - Agent action: [What agent does]
   - Validation: [How to validate]
   - Next step: [What comes next]

2. [Step 2]
   [Continue...]

## Coordination
- [How steps coordinate]
- [Dependencies]
- [Merge points]

## Quality Gates
- [ ] Gate 1: [Criteria]
- [ ] Gate 2: [Criteria]
- [ ] Gate 3: [Criteria]
```

**Implement Workflow**:

- [ ] Workflow designed
- [ ] Steps defined
- [ ] Coordination planned
- [ ] Quality gates set
- [ ] Workflow documented

**Save to**: `agents/workflows/[workflow-name].md`

---

## Activity 6: Agent Configuration Documentation

### Document Your Agent Setup

**Create**: `docs/agent-configuration.md`

**Template**:
```markdown
# Agent Configuration Documentation

## Agent Modes
- Default mode: [Mode]
- Mode selection criteria: [When to use each]

## Permissions
- File operations: [Settings]
- Code execution: [Settings]
- Git operations: [Settings]

## Context Management
- Default scope: [Scope]
- Context strategies: [Strategies]

## Workflow Patterns
- Pattern 1: [Description]
- Pattern 2: [Description]

## Best Practices
- [Practice 1]
- [Practice 2]

## Lessons Learned
- [Lesson 1]
- [Lesson 2]
```

- [ ] Configuration documented
- [ ] Patterns recorded
- [ ] Best practices captured
- [ ] Saved to repository

---

## Deliverable Checklist

- [ ] **Agent configuration complete**
  - Agent modes configured
  - Permissions set
  - Context scope defined
  - .cursorrules updated

- [ ] **Multi-file task executed**
  - Feature implemented across files
  - Consistency maintained
  - Agent output reviewed
  - Tests pass

- [ ] **Task decomposition**
  - Complex task broken down
  - Subtasks defined
  - Dependencies mapped
  - Sequence determined

- [ ] **Workflow pattern designed**
  - Pattern selected
  - Workflow documented
  - Coordination planned
  - Quality gates set

- [ ] **Documentation complete**
  - Configuration documented
  - Patterns recorded
  - Best practices captured
  - All committed to repository

---

## Reflection Questions

1. **What agent mode do you prefer and why?**
   _______________________________________________________________________
   _______________________________________________________________________

2. **How did the agent handle multi-file context?**
   _______________________________________________________________________
   _______________________________________________________________________

3. **What was most challenging about task decomposition?**
   _______________________________________________________________________
   _______________________________________________________________________

4. **How confident are you in configuring agents?**
   - [ ] Very confident
   - [ ] Somewhat confident
   - [ ] Neutral
   - [ ] Somewhat uncertain
   - [ ] Very uncertain

5. **What workflow pattern interests you most?**
   _______________________________________________________________________
   _______________________________________________________________________

---

## Troubleshooting

### Common Issues

**Agent makes unexpected changes**:
- Use Interactive mode
- Provide more specific instructions
- Set stricter permissions
- Review .cursorrules

**Agent doesn't understand context**:
- Provide more context in prompt
- Reference specific files
- Explain relationships
- Use codebase indexing

**Task too complex for agent**:
- Break into smaller subtasks
- Simplify instructions
- Use iterative approach
- Provide more guidance

**Issues encountered**:
_______________________________________________________________________
_______________________________________________________________________

**Resolution**:
_______________________________________________________________________
_______________________________________________________________________

---

## Additional Resources

### Official Documentation
- **[Cursor.AI Agent Modes](https://docs.cursor.com/agent/modes)**: Understanding agent modes
- **[Agent Overview](https://docs.cursor.com/agent/overview)**: Complete agent guide
- **[Composer Guide](https://docs.cursor.com/composer)**: Multi-file editing
- **[Multi-Agent Support](https://cursor.com/changelog/2-0)**: Multi-agent features
- **[`.cursorrules` Configuration](https://docs.cursor.com/best-practices)**: Configuration best practices

### Prompt Engineering
- **[Prompt Engineering Guide](https://www.promptingguide.ai/)**: Comprehensive prompting resource
- **[OpenAI Prompt Engineering](https://platform.openai.com/docs/guides/prompt-engineering)**: Official guide
- **[Prompt Patterns](https://www.promptingguide.ai/techniques)**: Advanced techniques

### Task Decomposition
- **[Task Management](https://www.atlassian.com/agile/project-management)**: Task breakdown strategies
- **[Workflow Design](https://www.workflowpatterns.com/)**: Workflow patterns

### Community Resources
- **[r/cursor on Reddit](https://www.reddit.com/r/cursor/)**: Configuration tips and examples
- **[Cursor.AI Blog](https://cursor.com/blog)**: Best practices and updates

---

## Next Steps

**Before Day 3**:
- [ ] Complete all activities above
- [ ] Review agent configuration
- [ ] Think about shared context strategies
- [ ] Explore codebase indexing
- [ ] Read Day 3 lesson preview

**Day 3 Preview**: Single Agent with Shared Context
- Shared context in codebases
- Codebase indexing and context management
- Agent context scoping strategies
- Maintaining consistency across files
- Context synchronization techniques

---

**Great work on Day 2!** You've mastered agent configuration and workflow design. Tomorrow, we'll focus on shared context management. 🚀
