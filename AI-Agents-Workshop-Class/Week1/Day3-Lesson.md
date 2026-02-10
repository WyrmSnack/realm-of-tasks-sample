# Day 3: Multi-Agent with Shared Context

## Learning Objectives

By the end of this lesson, you will be able to:
- Understand context management in Cursor.AI Agents
- Use @-mentions effectively for context control
- Apply context scoping strategies for different tasks
- Maintain consistency across files with multiple agents
- Coordinate multiple agents working on shared codebase
- Integrate version control with multi-agent workflows
- Optimize context usage for large codebases with parallel agents

## Overview

Today we focus on how Cursor.AI Agents work with context - the codebase, documentation, and knowledge they access to understand your project. You'll learn to manage context effectively so multiple agents can work consistently across your entire project, even with large codebases. We'll explore how multiple agents coordinate through shared context and isolated workspaces.

## Morning Session: Understanding Context in Cursor.AI

### What is Context in Cursor.AI?

**Context** is the information Cursor.AI Agent uses to understand your codebase and make decisions:
- **Codebase**: All source code files and their relationships
- **Documentation**: README, API docs, design documents, comments
- **Configuration**: Settings, environment variables, config files
- **Patterns**: Existing code patterns, conventions, architectural decisions
- **State**: Current project state, recent changes, active features

### Why Context Matters

**For Cursor.AI Agent**:
- Understands entire project, not just current file
- Maintains consistency across files
- Follows existing patterns and conventions
- Respects architectural decisions
- Builds on existing code rather than replacing it

**Context Enables**:
- Multi-file coordination
- Pattern recognition and replication
- Dependency understanding
- Style consistency
- Architectural awareness

### Context Types

**1. Code Context**:
- Source code files
- File relationships and dependencies
- Imports and exports
- Function and class definitions

**2. Documentation Context**:
- README files
- API documentation
- Design documents
- Comments and docstrings

**3. Configuration Context**:
- Environment variables
- Config files (`.cursorrules`, package.json, etc.)
- Build settings
- Deployment configs

**4. Knowledge Context**:
- Design patterns used in project
- Architectural decisions
- Coding conventions
- Best practices established

**5. State Context**:
- Current project state
- Recent changes
- Active features being developed
- Known issues or TODOs

## Cursor.AI Context Management: @-Mentions and File Selection

### The @-Mention System

Cursor.AI's @-mention system is the primary way to guide the agent's attention to specific parts of your codebase.

**How @-Mentions Work**:
1. Type `@` in Chat, Composer, or Agent Mode
2. Start typing a filename, function name, or folder name
3. Select from autocomplete suggestions
4. Agent includes that file/function/folder in its context

**Types of @-Mentions**:

**1. File Mentions** (`@filename.py`):
```
@models/user.py - References entire file
@routes/auth.py - Agent includes this file in context
```

**2. Function Mentions** (`@function_name`):
```
@authenticate_user - Finds and includes this function
@validate_email - Agent can see function implementation
```

**3. Folder Mentions** (`@foldername/`):
```
@tests/ - Includes all files in tests directory
@src/api/ - References entire directory
```

**4. Code Block Mentions**:
- Select code in editor
- Reference as `@code` or describe selection
- Agent includes selected code in context

### Context Window Management

**Understanding Context Limits**:
- Cursor.AI Agent has token limits on context it can process
- Large codebases may exceed context window
- Agent automatically selects relevant files
- You guide selection with @-mentions

**Context Window Optimization Strategies**:

**1. Selective Context with @-Mentions**:
- Use @-mentions to focus on relevant files only
- Don't include entire codebase unless necessary
- Reference specific files needed for the task

**Example**:
```
Instead of: "Refactor the authentication system"
Use: "Refactor @routes/auth.py and @middleware/auth.py 
      to use the new @models/user.py structure"
```

**2. Incremental Approach**:
- Work on one module/feature at a time
- Complete and commit before moving to next
- Agent maintains understanding of completed work through codebase

**3. Documentation as Context**:
- Well-documented code helps agent understand without reading everything
- Clear architecture docs reduce need for full codebase context
- Comments and docstrings provide context efficiently

**4. Pattern References**:
- Reference similar implementations instead of including all code
- Use @-mentions to show examples
- Agent learns patterns from examples

### Codebase Indexing and Search

**How Cursor.AI Indexes Your Codebase**:

**1. Automatic Indexing**:
- When you open a project, Cursor.AI automatically indexes structure
- Happens in background
- Updates as files change

**2. Structure Analysis**:
- Understands file organization
- Maps directory structure
- Recognizes project layout patterns

**3. Dependency Mapping**:
- Maps imports and exports
- Understands file relationships
- Tracks dependencies between modules

**4. Pattern Recognition**:
- Identifies coding patterns
- Recognizes conventions
- Understands architectural patterns

**5. Semantic Understanding**:
- Understands code meaning, not just syntax
- Recognizes relationships between components
- Understands data flow

**What Gets Indexed**:
- File structure and organization
- Code relationships (imports, exports, dependencies)
- Function and class definitions
- Documentation and comments
- Configuration files

### Context Scoping Strategies

**1. File-Level Context**:
- **Scope**: Single file
- **Use When**: Isolated changes, simple edits
- **Benefits**: Fast, focused, minimal tokens
- **Limitations**: No cross-file awareness
- **Example**: "Add error handling to @utils/validator.py"

**2. Module-Level Context**:
- **Scope**: Related files in module/package
- **Use When**: Feature development, module changes
- **Benefits**: Understands module structure, maintains consistency
- **Limitations**: Limited to module scope
- **Example**: "Refactor @api/auth/ to use new authentication pattern"

**3. Project-Level Context**:
- **Scope**: Entire codebase (what agent can access)
- **Use When**: Architecture changes, major refactoring
- **Benefits**: Full system understanding
- **Limitations**: May hit context limits, slower
- **Example**: "Review and update all API endpoints to follow new standards"

**4. Selective Context** (Recommended):
- **Scope**: Specific files you choose via @-mentions
- **Use When**: Related files for specific task
- **Benefits**: Balanced - relevant but not overwhelming
- **Example**: "Update @models/user.py and @routes/user.py to add profile picture support"

### Context Retrieval Patterns

**Pattern 1: Related Files**:
```
When working on file X, also include:
- Files that import X: @file_that_uses_x.py
- Files that X imports: @file_x_imports.py
- Files in same module: @module/other_files.py
- Related test files: @tests/test_x.py
```

**Pattern 2: Dependency Chain**:
```
When modifying feature Y, include:
- Core implementation: @features/y/core.py
- Dependent features: @features/y/dependencies.py
- Tests: @tests/test_y.py
- Documentation: @docs/y.md
```

**Pattern 3: Pattern Matching**:
```
When adding new feature, include:
- Similar existing features: @features/similar_feature/
- Pattern examples: @examples/pattern.py
- Related utilities: @utils/related.py
- Test patterns: @tests/test_pattern.py
```

## Afternoon Session: Maintaining Consistency

### Consistency Across Files

**What Needs Consistency**:
1. **Code Style**: Formatting, naming conventions, code organization
2. **Patterns**: Design patterns, architectural patterns, implementation patterns
3. **Structure**: File organization, module structure, project layout
4. **Documentation**: Style, completeness, format
5. **Dependencies**: Versions, imports, package management

### Agent Strategies for Consistency

**1. Pattern Following**:
- Agent analyzes existing patterns in codebase
- Replicates patterns in new code automatically
- Maintains consistency across files
- Respects architectural decisions

**2. Style Enforcement**:
- Agent follows code style defined in `.cursorrules`
- Maintains formatting consistency
- Uses consistent naming conventions
- Follows project conventions

**3. Dependency Management**:
- Agent understands dependencies between files
- Maintains import consistency
- Updates related files when dependencies change
- Handles breaking changes appropriately

**4. Documentation Sync**:
- Agent updates docs with code changes
- Maintains docstring consistency
- Keeps README current
- Syncs API documentation

### Managing Large Codebases

**Challenges with Large Codebases**:
- Context window limits
- Too many files to include
- Slower processing
- Harder to maintain consistency

**Strategies for Large Codebases**:

**1. Modular Approach**:
- Work on one module at a time
- Use @-mentions to focus on relevant module
- Complete module before moving to next
- Agent maintains understanding through codebase structure

**2. Documentation First**:
- Well-documented code reduces need for full context
- Architecture docs help agent understand structure
- Clear patterns documented in `.cursorrules`
- Comments explain complex logic

**3. Incremental Development**:
- Break large tasks into smaller, focused tasks
- Each task works with manageable context
- Build up understanding incrementally
- Commit frequently to track progress

**4. Pattern Libraries**:
- Create example files showing patterns
- Reference patterns instead of including all code
- Use @-mentions to show examples
- Document patterns in `.cursorrules`

### Token Optimization Strategies

**Understanding Token Usage**:
- Each file included adds tokens
- Large files consume more tokens
- Context window has limits
- Need to balance completeness with efficiency

**Optimization Techniques**:

**1. Selective Inclusion**:
- Only include files directly relevant to task
- Use @-mentions to be specific
- Don't include entire directories unless necessary

**2. Summary Instead of Full Code**:
- Describe patterns instead of including all code
- Reference similar implementations
- Use documentation to provide context

**3. Incremental Context**:
- Start with minimal context
- Add more context if agent needs it
- Let agent ask for clarification

**4. Codebase Search**:
- Agent can search codebase for relevant code
- Don't need to include everything upfront
- Agent retrieves what it needs

## Version Control Integration

### Git Workflow with Cursor.AI Agent

**Recommended Branch Strategy**:
- **Main Branch**: Production-ready code
- **Feature Branches**: Agent work on specific features
- **Agent Branches**: Specific agent tasks (optional)
- **Integration**: Merge agent work via pull requests

**Agent Git Workflow**:
1. Create feature branch for agent work
2. Agent works on branch (creates/modifies files)
3. Review agent changes thoroughly
4. Test and validate agent output
5. Commit agent work with descriptive messages
6. Create pull request for review
7. Merge to main after approval

### Commit Strategies

**Best Practices for Agent-Generated Code**:

**Pattern 1: Task-Based Commits**:
```
feat: Add user authentication system
- Implement login endpoint
- Add JWT token generation
- Create user model
- Write authentication tests
```

**Pattern 2: Incremental Commits**:
```
feat: Start user authentication
feat: Add login endpoint
feat: Add JWT token generation
test: Add authentication tests
docs: Update API documentation
```

**Pattern 3: Atomic Commits**:
- Each logical change in separate commit
- Small, focused commits
- Easy to review and revert
- Clear commit messages

### Handling Agent Changes

**Review Process**:
1. **Review All Changes**: Never skip code review
2. **Test Thoroughly**: Run all tests, verify functionality
3. **Check Consistency**: Ensure style and patterns maintained
4. **Validate Quality**: Code quality, error handling, edge cases
5. **Document Changes**: Update documentation if needed

**Common Issues**:
- Agent may make unexpected changes
- Style inconsistencies
- Missing error handling
- Incomplete implementations

**Solutions**:
- Clear instructions and context
- Comprehensive `.cursorrules`
- Iterative refinement
- Human review and correction

## Best Practices

### Context Management Best Practices

**1. Provide Rich Context**:
- Use @-mentions to include related files
- Reference patterns and examples
- Explain relationships and dependencies
- Share architectural decisions

**2. Scope Appropriately**:
- Use right scope for task (file, module, or selective)
- Don't overload with unnecessary context
- Focus on relevant files only
- Balance completeness and efficiency

**3. Maintain Context Freshness**:
- Work with current codebase state
- Update context if codebase changes
- Refresh understanding when needed
- Validate context accuracy

**4. Document Context Decisions**:
- Note which files to include for common tasks
- Document context patterns that work well
- Share effective context strategies
- Update `.cursorrules` with context guidelines

### Common Pitfalls

**Pitfall 1: Insufficient Context**
- Problem: Agent doesn't understand project or patterns
- Solution: Provide more context, use @-mentions, reference examples

**Pitfall 2: Too Much Context**
- Problem: Overwhelming, slow, hits token limits
- Solution: Scope appropriately, be selective with @-mentions

**Pitfall 3: Stale Context**
- Problem: Context is outdated, agent works with old code
- Solution: Ensure agent sees current codebase, refresh if needed

**Pitfall 4: No Pattern References**
- Problem: Agent doesn't follow existing patterns
- Solution: Use @-mentions to show examples, document patterns in `.cursorrules`

**Pitfall 5: Ignoring Context Limits**
- Problem: Trying to include too much, agent can't process
- Solution: Break into smaller tasks, use selective context, work incrementally

## Resources and Next Steps

### Essential Resources

**Cursor.AI Documentation**:
- Context Management: https://docs.cursor.com/context
- @-Mentions Guide: https://docs.cursor.com/composer
- Codebase Indexing: Cursor.AI automatically handles this

**Best Practices**:
- Context scoping strategies
- @-mention patterns
- Large codebase management
- Token optimization techniques

### Today's Deliverables

1. **Context Management Practice**:
   - Used @-mentions effectively in a task
   - Managed context for large codebase
   - Maintained consistency across files
   - Documented context strategies

2. **Agent Workflow with Context**:
   - Multi-file task with proper context management
   - Consistency maintained across files
   - Git integration working
   - Results validated

### Preparation for Day 4

- Review task orchestration concepts
- Think about complex task breakdown
- Explore how to guide agent through multi-step tasks
- Read about workflow patterns

## Summary and Key Takeaways

**Today you learned**:
- What context is in Cursor.AI and why it matters
- How to use @-mentions to guide agent attention
- Context scoping strategies for different tasks
- How to maintain consistency across files
- Version control integration with agent
- Strategies for managing large codebases

**Key principles to remember**:
1. Use @-mentions to provide focused context
2. Scope context appropriately for the task
3. Maintain consistency across all files
4. Integrate with version control properly
5. Optimize context usage for large codebases

**Next steps**:
- Complete Day 3 worksheet
- Practice using @-mentions
- Execute multi-file task with context management
- Prepare for Day 4 on task orchestration

## Resources and Further Reading

### Official Documentation
- **[Cursor.AI Context Management](https://docs.cursor.com/getting-started/concepts)**: Understanding codebase context
- **[@-Mentions Guide](https://docs.cursor.com/composer)**: Using @-mentions effectively
- **[Multi-Agent Workspaces](https://cursor.com/changelog/2-0)**: Isolated workspaces in Cursor 2.0
- **[Agent Coordination](https://docs.cursor.com/agent/overview)**: Multi-agent coordination patterns

### Context Management Resources
- **[Codebase Indexing](https://docs.cursor.com/getting-started/concepts#codebase-indexing)**: How Cursor.AI indexes your code
- **[Context Window Optimization](https://www.promptingguide.ai/techniques/context_management)**: Managing context limits
- **[Large Codebase Strategies](https://docs.cursor.com/best-practices)**: Best practices for large projects

### Multi-Agent Resources
- **[Multi-Agent Systems Guide](https://docs.cursor.com/agent/modes)**: Native multi-agent capabilities
- **[Isolated Workspaces](https://cursor.com/changelog/2-0)**: Understanding Git worktrees and isolated workspaces
- **[Agent Coordination Patterns](Resources/Agent-Orchestration-Patterns.md)**: Course resource on orchestration

### Version Control Integration
- **[Git Documentation](https://git-scm.com/doc)**: Complete Git reference
- **[GitHub Workflows](https://guides.github.com/)**: GitHub collaboration guides
- **[Git Worktrees](https://git-scm.com/docs/git-worktree)**: Understanding Git worktrees for isolated workspaces

### Community Resources
- **[r/cursor Discussions](https://www.reddit.com/r/cursor/)**: Community tips on context management
- **[Cursor.AI Blog](https://cursor.com/blog)**: Latest features and best practices

---

**Excellent work!** You've mastered context management with Cursor.AI Agent. Tomorrow, we'll focus on orchestrating complex multi-step tasks.
