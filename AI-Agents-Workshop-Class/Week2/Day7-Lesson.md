# Day 7: Context Management Mastery

## Learning Objectives

By the end of this lesson, you will be able to:
- Create advanced `.cursorrules` patterns for complex projects
- Optimize context usage for large codebases
- Manage documentation effectively with Cursor.AI Agent
- Integrate Git workflows with agent development
- Implement context optimization strategies
- Handle large projects efficiently

## Overview

Today we master context management for Cursor.AI Agent. You'll learn advanced `.cursorrules` patterns, context optimization techniques, documentation management, and strategies for working with large codebases effectively.

## Morning Session: Advanced `.cursorrules` Patterns

### Advanced Configuration Patterns

**Pattern 1: Project-Specific Rules**
```
You are an expert [role] working on [project type].

Project Context:
- Architecture: [architecture type]
- Tech Stack: [technologies]
- Patterns: [key patterns]
- Standards: [coding standards]

Guidelines:
- [Project-specific guidelines]
- [Team conventions]
- [Architectural principles]
```

**Pattern 2: Module-Specific Rules**
```
When working on [module name]:
- Follow [module-specific patterns]
- Use [module conventions]
- Reference [related modules]
- Maintain [module standards]
```

**Pattern 3: Task-Specific Rules**
```
For [task type] tasks:
- [Task-specific guidelines]
- [Required patterns]
- [Quality requirements]
- [Success criteria]
```

### Comprehensive `.cursorrules` Example

**Large Project Configuration**:
```
You are an expert full-stack developer working on a microservices e-commerce platform.

Project Architecture:
- Microservices architecture with API Gateway
- Frontend: React with TypeScript
- Backend: Node.js with Express
- Database: PostgreSQL with Prisma ORM
- Message Queue: RabbitMQ
- Caching: Redis
- Authentication: JWT with refresh tokens

Service Structure:
- User Service: Authentication, profiles, preferences
- Product Service: Catalog, inventory, search
- Order Service: Orders, payments, fulfillment
- Notification Service: Email, SMS, push notifications

Guidelines:
- Follow microservices best practices
- Use async/await for all I/O operations
- Implement proper error handling with custom error classes
- Use dependency injection for services
- Write comprehensive tests (unit, integration, e2e)
- Document all public APIs
- Follow RESTful API design principles
- Use TypeScript strict mode
- Implement proper logging with structured logs
- Use environment variables for configuration

Code Style:
- TypeScript: Strict mode, no any types
- ESLint + Prettier for formatting
- Maximum line length: 100 characters
- Use meaningful variable names
- Prefer const over let
- Use async/await over promises
- Use arrow functions for callbacks

Testing Requirements:
- Unit tests: 80%+ coverage
- Integration tests for all APIs
- E2E tests for critical flows
- Use Jest for testing
- Mock external services
- Use test fixtures for common data

Documentation:
- All public functions must have JSDoc comments
- API endpoints documented with OpenAPI/Swagger
- README for each service
- Architecture decision records (ADRs)
- Update CHANGELOG for significant changes

Security:
- Validate all inputs
- Sanitize user data
- Use parameterized queries
- Implement rate limiting
- Use HTTPS only
- Store secrets securely
```

### Dynamic Configuration Strategies

**Strategy 1: Environment-Based Rules**
- Development: More permissive, focus on speed
- Production: Strict rules, focus on quality
- Testing: Test-specific patterns

**Strategy 2: Feature-Based Rules**
- Different rules for different feature areas
- Module-specific guidelines
- Task-specific patterns

**Strategy 3: Progressive Rules**
- Start with basic rules
- Add complexity as project grows
- Refine based on experience

## Context Optimization for Large Projects

### Understanding Context Limits

**Context Window Constraints**:
- Cursor.AI has token limits
- Large codebases exceed limits
- Need selective context inclusion
- Optimization is crucial

### Optimization Strategies

**Strategy 1: Modular Context**
- Work on one module at a time
- Use @-mentions for module files
- Complete module before moving to next
- Agent maintains understanding through codebase

**Strategy 2: Documentation as Context**
- Well-documented code reduces need for full context
- Architecture docs provide structure
- API docs explain interfaces
- Pattern docs show conventions

**Strategy 3: Incremental Development**
- Break large tasks into smaller ones
- Each task uses manageable context
- Build understanding incrementally
- Commit frequently

**Strategy 4: Pattern References**
- Reference patterns instead of including all code
- Use @-mentions to show examples
- Document patterns in `.cursorrules`
- Create pattern libraries

### Large Codebase Management

**Challenge**: 1000+ file codebase

**Approach**:
1. **Organize by Modules**:
   - Work on one module at a time
   - Use @-mentions for module files only
   - Complete module before next

2. **Use Documentation**:
   - Architecture documentation
   - API documentation
   - Pattern documentation
   - Reduces need for code context

3. **Incremental Tasks**:
   - Small, focused tasks
   - Manageable context per task
   - Build up incrementally

4. **Selective @-Mentions**:
   - Only include relevant files
   - Use @-mentions strategically
   - Don't include entire codebase

## Afternoon Session: Documentation Management

### Managing Documentation with Agent

**Documentation Types**:

**1. Code Documentation**:
- Docstrings and comments
- Function documentation
- Class documentation
- Module documentation

**2. API Documentation**:
- Endpoint documentation
- Request/response schemas
- Authentication requirements
- Error responses

**3. Architecture Documentation**:
- System architecture
- Design decisions
- Patterns and conventions
- Integration points

**4. User Documentation**:
- README files
- User guides
- Setup instructions
- Troubleshooting guides

### Documentation Workflow

**Pattern 1: Documentation-First**
- Document before implementing
- Agent uses docs as context
- Reduces need for code context
- Better understanding

**Pattern 2: Code-Documentation Sync**
- Agent updates docs with code changes
- Maintains consistency
- Keeps docs current
- Automated sync

**Pattern 3: Documentation as Context**
- Use docs to provide context
- Reference architecture docs
- Use API docs for integration
- Pattern docs for conventions

### Documentation Examples

**Agent Prompt for Documentation**:
```
Update documentation for the user authentication system:

Context:
- Code: @routes/auth.py, @models/user.py
- Existing docs: @docs/api.md
- Pattern: Follow @docs/example.md format

Tasks:
1. Update API documentation with new endpoints
2. Add authentication flow diagrams
3. Update code examples
4. Add error handling documentation
5. Update security best practices

Success Criteria:
- [ ] All endpoints documented
- [ ] Examples are current
- [ ] Diagrams are clear
- [ ] Security section updated
```

## Git Workflow Integration

### Git Workflow Patterns

**Pattern 1: Feature Branch Workflow**
- Create feature branch
- Agent works on branch
- Review and test
- Merge to main

**Pattern 2: Incremental Commits**
- Commit after each logical unit
- Clear commit messages
- Easy to review
- Easy to revert

**Pattern 3: Quality Gates**
- Test before commit
- Review before merge
- Quality checks
- Documentation updated

### Agent Git Workflow

**Recommended Workflow**:
1. **Create Branch**:
   ```
   git checkout -b feature/user-profile
   ```

2. **Agent Development**:
   - Agent creates/modifies files
   - Review agent output
   - Test changes

3. **Commit Work**:
   ```
   git add .
   git commit -m "feat: Add user profile management
   
   - Create profile model and migration
   - Implement profile API endpoints
   - Add frontend profile components
   - Write comprehensive tests
   - Update documentation"
   ```

4. **Push and Review**:
   ```
   git push origin feature/user-profile
   # Create pull request
   # Review and test
   # Merge when ready
   ```

### Commit Message Best Practices

**Format**:
```
type(scope): subject

body (optional)

footer (optional)
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

**Examples**:
```
feat(auth): Add JWT token refresh endpoint

- Implement refresh token generation
- Add refresh endpoint to API
- Update authentication middleware
- Write integration tests

Closes #123
```

## Best Practices

### 1. Comprehensive `.cursorrules`
- Define project context clearly
- Specify all guidelines
- Document patterns
- Keep updated

### 2. Context Optimization
- Use @-mentions selectively
- Work incrementally
- Use documentation
- Optimize for project size

### 3. Documentation Management
- Keep docs current
- Use docs as context
- Document patterns
- Maintain consistency

### 4. Git Integration
- Use feature branches
- Commit frequently
- Clear commit messages
- Review before merge

## Common Challenges and Solutions

**Challenge 1: Large Codebase Context**
- **Problem**: Too many files, hits context limits
- **Solution**: Work incrementally, use @-mentions, use documentation

**Challenge 2: Complex `.cursorrules`**
- **Problem**: Rules become too complex
- **Solution**: Organize by sections, use comments, keep it maintainable

**Challenge 3: Documentation Sync**
- **Problem**: Docs get out of sync with code
- **Solution**: Update docs with code changes, use agent to maintain sync

**Challenge 4: Context Optimization**
- **Problem**: Not sure what to include
- **Solution**: Start minimal, add context as needed, use @-mentions strategically

## Resources and Next Steps

### Essential Resources

**Advanced Configuration**:
- `.cursorrules` best practices
- Context optimization strategies
- Large project management
- Documentation patterns

### Today's Deliverables

1. **Advanced `.cursorrules`**:
   - Created comprehensive configuration
   - Documented patterns
   - Optimized for project

2. **Context Optimization**:
   - Implemented optimization strategies
   - Managed large codebase
   - Documented approach

### Preparation for Day 8

- Review task orchestration concepts
- Think about complex task breakdown
- Explore dependency management
- Read about quality gates

## Summary and Key Takeaways

**Today you learned**:
- Advanced `.cursorrules` patterns
- Context optimization strategies
- Documentation management
- Git workflow integration
- Large codebase management

**Key principles to remember**:
1. Comprehensive `.cursorrules` guide agent effectively
2. Optimize context for project size
3. Use documentation to provide context
4. Integrate Git workflows properly
5. Work incrementally on large projects

**Next steps**:
- Complete Day 7 worksheet
- Create advanced `.cursorrules`
- Optimize context for your project
- Prepare for Day 8 on complex task orchestration

## Resources and Further Reading

### Advanced Configuration
- **[Cursor.AI Documentation](https://docs.cursor.com/)**: Complete configuration reference
- **[`.cursorrules` Best Practices](https://docs.cursor.com/best-practices)**: Official best practices
- **[Configuration Patterns](Resources/AI-Agent-Best-Practices.md)**: Course resource on best practices

### Context Optimization
- **[Context Window Management](https://www.promptingguide.ai/techniques/context_management)**: Managing context limits
- **[Token Optimization](https://platform.openai.com/docs/guides/prompt-engineering)**: Optimizing token usage
- **[Large Codebase Strategies](https://docs.cursor.com/best-practices)**: Working with large projects

### Documentation Management
- **[Technical Writing Guide](https://developers.google.com/tech-writing)**: Google's technical writing guide
- **[API Documentation](https://swagger.io/specification/)**: OpenAPI/Swagger documentation
- **[Markdown Guide](https://www.markdownguide.org/)**: Markdown formatting reference

### Git Workflows
- **[Git Documentation](https://git-scm.com/doc)**: Complete Git reference
- **[GitHub Flow](https://guides.github.com/introduction/flow/)**: GitHub workflow guide
- **[Git Worktrees](https://git-scm.com/docs/git-worktree)**: Isolated workspace management
- **[Commit Message Guidelines](https://www.conventionalcommits.org/)**: Conventional commits standard

### Community Resources
- **[r/cursor Discussions](https://www.reddit.com/r/cursor/)**: Configuration tips and examples
- **[Cursor.AI Blog](https://cursor.com/blog)**: Latest features and updates

---

**Excellent work!** You've mastered context management. Tomorrow, we'll focus on orchestrating complex multi-step tasks.
