# Day 3 Worksheet: Multi-Agent with Shared Context

**Estimated Time**: 3-4 hours  
**Focus**: Multi-agent context management, isolated workspaces, coordination, codebase indexing, consistency, version control integration

---

## Learning Objectives

By the end of this worksheet, you will be able to:
- Implement shared context management strategies
- Configure codebase indexing for agents
- Apply context scoping strategies
- Maintain consistency across files
- Integrate agents with version control
- Implement context synchronization

---

## Pre-Activity: Context Planning

### Activity 1: Analyze Your Project Context

**Document your project's context**:

**Code Structure**:
- Main modules: _______________________________________________________________________
- Key files: _______________________________________________________________________
- Dependencies: _______________________________________________________________________

**Documentation**:
- README: _______________________________________________________________________
- API docs: _______________________________________________________________________
- Design docs: _______________________________________________________________________

**Patterns and Conventions**:
- Code style: _______________________________________________________________________
- Design patterns: _______________________________________________________________________
- Architecture: _______________________________________________________________________

---

## Activity 2: Configure Codebase Indexing

### Step 1: Enable Codebase Indexing

**In Cursor.AI**:
- [ ] Enable codebase indexing
- [ ] Configure indexing scope
- [ ] Set indexing preferences
- [ ] Verify indexing works

**Test Indexing**:
- [ ] Agent can find files
- [ ] Agent understands relationships
- [ ] Agent recognizes patterns
- [ ] Agent accesses documentation

### Step 2: Document Context Strategy

**Create**: `docs/context-strategy.md`

**Template**:
```markdown
# Context Management Strategy

## Codebase Structure
[Describe your codebase structure]

## Context Scoping Rules
- File-level: [When to use]
- Module-level: [When to use]
- Project-level: [When to use]
- Selective: [When to use]

## Context Patterns
- Pattern 1: [Description]
- Pattern 2: [Description]

## Consistency Rules
- Code style: [Rules]
- Patterns: [Rules]
- Documentation: [Rules]
```

- [ ] Context strategy documented
- [ ] Scoping rules defined
- [ ] Patterns identified
- [ ] Saved to repository

---

## Activity 3: Multi-File Task with Context

### Task: Implement Feature with Context Awareness

**Feature**: Add a new feature that requires changes across multiple files

**Example**: "Add email notification system"

**Agent Prompt with Context**:
```
Context:
- Project structure: [Describe]
- Related files: [List files]
- Existing patterns: [Describe patterns]
- Dependencies: [List dependencies]

Task: [Your task]
- Goal: [What to achieve]
- Files to modify: [List]
- Patterns to follow: [List]
- Success criteria: [List]
```

**Agent Execution**:
- [ ] Agent accessed context
- [ ] Agent maintained consistency
- [ ] Agent followed patterns
- [ ] Agent updated related files

**Review Consistency**:

**Code Style**:
- [ ] Consistent formatting
- [ ] Consistent naming
- [ ] Consistent structure

**Patterns**:
- [ ] Followed existing patterns
- [ ] Maintained architecture
- [ ] Used established conventions

**Documentation**:
- [ ] Updated related docs
- [ ] Maintained doc style
- [ ] Kept docs current

**Issues Found**:
_______________________________________________________________________
_______________________________________________________________________

**Resolutions**:
_______________________________________________________________________
_______________________________________________________________________

---

## Activity 4: Context Scoping Exercise

### Test Different Context Scopes

**Test 1: File-Level Context**

**Task**: "Add error handling to function X in file Y"

**Context Used**: Single file only

**Result**:
- [ ] Agent worked with file-level context
- [ ] Changes were appropriate
- [ ] No cross-file issues

**Test 2: Module-Level Context**

**Task**: "Refactor module Z to use new pattern"

**Context Used**: All files in module

**Result**:
- [ ] Agent understood module structure
- [ ] Changes were consistent
- [ ] Module integrity maintained

**Test 3: Project-Level Context**

**Task**: "Update all API endpoints to use new authentication"

**Context Used**: Entire codebase

**Result**:
- [ ] Agent found all relevant files
- [ ] Changes were comprehensive
- [ ] Consistency maintained

**Observations**:
_______________________________________________________________________
_______________________________________________________________________

---

## Activity 5: Version Control Integration

### Set Up Git Workflow with Agent

**Step 1: Create Feature Branch**

```bash
git checkout -b feature/agent-task-[description]
```

**Step 2: Agent Works on Branch**

- [ ] Agent creates/modifies files
- [ ] Changes are on feature branch
- [ ] No conflicts with main

**Step 3: Review Agent Changes**

```bash
git status
git diff
```

**Review**:
- [ ] Changes are appropriate
- [ ] Code quality is good
- [ ] Tests pass
- [ ] Documentation updated

**Step 4: Commit Agent Work**

```bash
git add .
git commit -m "feat: [Description of agent work]

- [Change 1]
- [Change 2]
- [Change 3]"
```

**Step 5: Create Pull Request**

- [ ] PR created
- [ ] Description includes agent work
- [ ] Ready for review

**Document Workflow**:

**File**: `docs/git-workflow-with-agents.md`

```markdown
# Git Workflow with Agents

## Branch Strategy
- Main: [Description]
- Feature branches: [Description]
- Agent branches: [Description]

## Commit Patterns
- [Pattern 1]
- [Pattern 2]

## Review Process
- [Process steps]

## Merge Strategy
- [Strategy]
```

- [ ] Git workflow documented
- [ ] Branch strategy defined
- [ ] Commit patterns established
- [ ] Saved to repository

---

## Activity 6: Context Synchronization

### Implement Context Sync

**Scenario**: Agent makes changes, context needs updating

**Step 1: Document Context State**

**Before Agent Work**:
- Files: [List]
- State: [Describe]
- Patterns: [List]

**Step 2: Agent Makes Changes**

- [ ] Agent modifies files
- [ ] Changes tracked
- [ ] Context updated

**Step 3: Validate Context Sync**

**After Agent Work**:
- [ ] Context reflects changes
- [ ] Relationships updated
- [ ] Patterns maintained
- [ ] Documentation synced

**Context Sync Log**:

**File**: `monitoring/context-sync-log.md`

```markdown
# Context Synchronization Log

## [Date] - [Task]
- Context before: [State]
- Agent changes: [Changes]
- Context after: [State]
- Sync status: [Success/Issues]
- Notes: [Notes]
```

- [ ] Context sync implemented
- [ ] Sync log maintained
- [ ] Validation working
- [ ] Saved to repository

---

## Deliverable Checklist

- [ ] **Context management configured**
  - Codebase indexing enabled
  - Context strategy documented
  - Scoping rules defined
  - Patterns identified

- [ ] **Multi-file task executed**
  - Feature implemented with context
  - Consistency maintained
  - Patterns followed
  - Documentation updated

- [ ] **Context scoping tested**
  - Different scopes tested
  - Appropriate scope selected
  - Results documented
  - Best practices identified

- [ ] **Version control integrated**
  - Git workflow established
  - Branch strategy defined
  - Commit patterns used
  - PR process working

- [ ] **Context synchronization**
  - Sync mechanism implemented
  - Sync log maintained
  - Validation working
  - All documented

---

## Reflection Questions

1. **How did context affect agent output quality?**
   _______________________________________________________________________
   _______________________________________________________________________

2. **What context scope worked best for different tasks?**
   _______________________________________________________________________
   _______________________________________________________________________

3. **What was most challenging about maintaining consistency?**
   _______________________________________________________________________
   _______________________________________________________________________

4. **How well did version control integration work?**
   _______________________________________________________________________
   _______________________________________________________________________

5. **What would you improve in your context management?**
   _______________________________________________________________________
   _______________________________________________________________________

---

## Troubleshooting

### Common Issues

**Agent doesn't use context**:
- Provide explicit context in prompt
- Reference specific files
- Enable codebase indexing
- Check context scope settings

**Inconsistent output**:
- Provide more context
- Reference patterns explicitly
- Use project-level context
- Review consistency rules

**Context conflicts**:
- Resolve conflicts manually
- Update context before agent work
- Use version control
- Maintain single source of truth

**Issues encountered**:
_______________________________________________________________________
_______________________________________________________________________

**Resolution**:
_______________________________________________________________________
_______________________________________________________________________

---

## Additional Resources

### Context Management
- **[Cursor.AI Context Management](https://docs.cursor.com/getting-started/concepts)**: Official context guide
- **[@-Mentions Guide](https://docs.cursor.com/composer)**: Using @-mentions effectively
- **[Multi-Agent Workspaces](https://cursor.com/changelog/2-0)**: Isolated workspaces
- **[Context Optimization](https://www.promptingguide.ai/techniques/context_management)**: Managing context limits

### Codebase Indexing
- **[Codebase Indexing](https://docs.cursor.com/getting-started/concepts#codebase-indexing)**: How Cursor indexes code
- **[Large Codebase Strategies](https://docs.cursor.com/best-practices)**: Working with large projects

### Version Control
- **[Git Documentation](https://git-scm.com/doc)**: Complete Git reference
- **[Git Workflows](https://www.atlassian.com/git/tutorials/comparing-workflows)**: Workflow patterns
- **[GitHub Guides](https://guides.github.com/)**: GitHub collaboration
- **[Git Worktrees](https://git-scm.com/docs/git-worktree)**: Isolated workspace management

### Multi-Agent Resources
- **[Multi-Agent Systems Guide](Resources/Multi-Agent-Systems.md)**: Course resource
- **[Agent Coordination](Resources/Agent-Orchestration-Patterns.md)**: Orchestration patterns

### Community Resources
- **[r/cursor Discussions](https://www.reddit.com/r/cursor/)**: Context management tips
- **[Cursor.AI Blog](https://cursor.com/blog)**: Latest features

---

## Next Steps

**Before Day 4**:
- [ ] Complete all activities above
- [ ] Review context management
- [ ] Think about task orchestration
- [ ] Explore complex task breakdown
- [ ] Read Day 4 lesson preview

**Day 4 Preview**: Agent Task Orchestration
- Breaking down complex tasks
- Task sequencing and dependencies
- Agent decision-making patterns
- Error handling and recovery
- Orchestrating complex multi-step tasks

---

**Great work on Day 3!** You've mastered shared context management. Tomorrow, we'll focus on orchestrating complex tasks. 🚀
