# Prompt Engineering Guide for Cursor.AI Agent

## Principles of Effective Prompting

### 1. Be Specific and Contextual
- Clearly state what you want the agent to do
- Provide full context about the codebase
- Use @-mentions to reference specific files
- Define success criteria clearly

### 2. Provide Rich Context
- Use @-mentions for relevant files
- Explain existing patterns
- Share architectural decisions
- Reference related components

### 3. Structure Tasks Clearly
- Break complex tasks into steps
- Define dependencies
- Specify sequence
- Set boundaries and constraints

### 4. Iterate and Refine
- Start with high-level request
- Refine based on results
- Build on previous outputs
- Provide feedback for improvement

## Prompt Templates for Cursor.AI Agent

### Multi-File Code Generation

**Template**:
```
Context:
- Project: [Project description]
- Related files: @file1.py, @file2.py
- Existing patterns: @example.py
- Architecture: [Architectural decisions]

Task: [Clear task description]
- Goal: [What to achieve]
- Files to create/modify: [List]
- Patterns to follow: [Reference with @]
- Success criteria: [List]

Generate code that:
- Follows existing patterns
- Maintains consistency
- Includes tests
- Is well-documented
```

### Complex Feature Development

**Template**:
```
Implement [feature name]:

Context:
- Project: @README.md
- Related: @models/user.py, @routes/auth.py
- Pattern: Follow @examples/feature-pattern.md

Steps:
1. [Step 1 description]
2. [Step 2 description]
3. [Step 3 description]

Requirements:
- [Requirement 1]
- [Requirement 2]
- [Requirement 3]

Success Criteria:
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3
```

### Refactoring Task

**Template**:
```
Refactor @module/old_code.py:

Context:
- Current: @module/old_code.py
- Target pattern: @module/example.py
- Related files: @module/related.py

Analysis:
- Current issues: [issues]
- Improvements needed: [improvements]
- Target pattern: [pattern description]

Steps:
1. Analyze current implementation
2. Design refactored version
3. Implement refactoring
4. Update tests
5. Verify functionality maintained

Success Criteria:
- [ ] Functionality maintained
- [ ] Code quality improved
- [ ] Tests updated and passing
- [ ] Documentation updated
```

### Testing Task

**Template**:
```
Create comprehensive tests for @routes/api.py:

Context:
- Code: @routes/api.py
- Pattern: Follow @tests/test_example.py
- Framework: [test framework]
- Coverage target: [percentage]%

Requirements:
- Test all endpoints
- Test success cases
- Test error cases
- Test edge cases
- Mock external dependencies
- Use fixtures for test data

Success Criteria:
- [ ] All tests pass
- [ ] Coverage above target
- [ ] All endpoints tested
- [ ] Error cases covered
```

## Advanced Prompting Techniques

### Chain-of-Thought Prompting

```
Task: [Complex task]

Let's think step by step:
1. First, [step 1]
2. Then, [step 2]
3. Finally, [step 3]

Now implement:
[Implementation request]
```

### Example-Driven Prompting

```
Task: [Task description]

Examples of similar implementations:
@example1.py - Shows pattern A
@example2.py - Shows pattern B

Follow these patterns to implement:
[Implementation request]
```

### Constraint-Based Prompting

```
Task: [Task description]

Constraints:
- Must use [technology]
- Must follow [pattern]
- Must not [restriction]
- Must include [requirement]

Implementation:
[Implementation request]
```

## Context Management in Prompts

### Using @-Mentions Effectively

**File Mentions**:
```
Modify @routes/auth.py to add email validation
```

**Function Mentions**:
```
Refactor @authenticate_user to use JWT
```

**Folder Mentions**:
```
Review all files in @api/ and add error handling
```

**Multiple Mentions**:
```
Update @models/user.py and @routes/user.py to add profile picture support
```

### Context Optimization

**Good** (Selective):
```
Context:
- Related: @models/user.py, @routes/user.py
- Pattern: @examples/user-pattern.py
```

**Bad** (Too Much):
```
Context: Include entire codebase
```

## Prompt Structure Best Practices

### 1. Clear Sections
- Context section
- Task section
- Requirements section
- Success criteria section

### 2. Specific Details
- Exact file names with @
- Specific patterns to follow
- Clear requirements
- Measurable success criteria

### 3. Examples and References
- Reference similar code with @
- Show patterns with examples
- Provide context through references
- Use existing code as guide

### 4. Iterative Approach
- Start high-level
- Refine based on results
- Build incrementally
- Provide feedback

## Common Prompting Mistakes

### Mistake 1: Too Vague
❌ "Add authentication"
✅ "Create JWT-based authentication with login, logout, and token refresh endpoints following the pattern in @routes/example.py"

### Mistake 2: No Context
❌ "Create user model"
✅ "Create user model in @models/user.py following the pattern in @models/example.py, with fields: email, password, name, created_at"

### Mistake 3: Too Complex
❌ "Build entire e-commerce platform"
✅ Break into smaller tasks:
- "Create product model and API endpoints"
- "Create shopping cart functionality"
- "Implement checkout process"

### Mistake 4: Missing Success Criteria
❌ "Add tests"
✅ "Add comprehensive tests for @routes/api.py with 85%+ coverage, testing all endpoints, error cases, and edge cases"

## Prompt Examples

### Example 1: Feature Implementation

```
Implement user profile management:

Context:
- Existing: @models/user.py, @routes/auth.py
- Pattern: Follow @routes/example.py structure
- Database: @database/schema.prisma

Task: Create profile management endpoints
- GET /api/users/{id}/profile
- PUT /api/users/{id}/profile
- DELETE /api/users/{id}/profile

Requirements:
- Use existing authentication middleware
- Validate all inputs
- Handle errors gracefully
- Include comprehensive tests
- Update API documentation

Success Criteria:
- [ ] All endpoints work
- [ ] Authentication required
- [ ] Input validation in place
- [ ] Tests passing (85%+ coverage)
- [ ] Documentation updated
```

### Example 2: Refactoring

```
Refactor authentication system from session-based to JWT:

Context:
- Current: @middleware/session_auth.py
- Target: Follow @middleware/jwt_example.py pattern
- Related: @routes/auth.py, @models/user.py

Steps:
1. Analyze current session implementation
2. Design JWT-based system
3. Implement JWT middleware
4. Migrate endpoints incrementally
5. Update tests
6. Remove old session code

Success Criteria:
- [ ] JWT authentication working
- [ ] All endpoints migrated
- [ ] Tests passing
- [ ] Old code removed
- [ ] Documentation updated
```

## Best Practices

### 1. Start with Context
- Always provide project context
- Use @-mentions for files
- Reference patterns
- Explain relationships

### 2. Be Specific
- Clear task descriptions
- Specific requirements
- Measurable criteria
- Exact file references

### 3. Break Down Complex Tasks
- Divide large tasks
- Sequence logically
- Manage dependencies
- Set quality gates

### 4. Iterate and Refine
- Start high-level
- Refine based on results
- Provide feedback
- Improve prompts

## External Resources

### Prompt Engineering Guides
- **[OpenAI Prompt Engineering](https://platform.openai.com/docs/guides/prompt-engineering)**: Official OpenAI guide
- **[Anthropic Prompt Engineering](https://docs.anthropic.com/claude/docs/prompt-engineering)**: Claude prompt engineering
- **[Prompt Engineering Guide](https://www.promptingguide.ai/)**: Comprehensive prompting resource
- **[Prompt Patterns](https://www.promptingguide.ai/techniques)**: Advanced prompting techniques

### Research and Best Practices
- **[Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)**: Original CoT paper
- **[Few-Shot Learning](https://www.promptingguide.ai/techniques/fewshot)**: Example-driven prompting
- **[Prompt Engineering Research](https://arxiv.org/search/?query=prompt+engineering)**: Latest research papers

### Community Resources
- **[r/cursor Discussions](https://www.reddit.com/r/cursor/)**: Prompt engineering tips
- **[Prompt Engineering Subreddit](https://www.reddit.com/r/PromptEngineering/)**: Prompt engineering community
- **[Cursor.AI Blog](https://cursor.com/blog)**: Prompting best practices

---

**Use these templates and techniques for effective Cursor.AI Agent prompting!**
