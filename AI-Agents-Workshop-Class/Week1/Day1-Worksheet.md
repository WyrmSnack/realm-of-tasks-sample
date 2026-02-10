# Day 1 Worksheet: Introduction to Cursor.AI Agent

**Estimated Time**: 3-4 hours  
**Focus**: Course orientation, Cursor.AI Agent concepts, setup, and first agent task

---

## Learning Objectives

By the end of this worksheet, you will be able to:
- Understand what Cursor.AI Agent is and how it works
- Distinguish between AI assistants and AI agents
- Set up Cursor.AI with agent capabilities
- Understand Cursor.AI interface modes (Chat, Composer, Agent)
- Create and configure a GitHub repository
- Execute your first multi-file agent task
- Reflect on how Cursor.AI Agent can enhance your software development workflow

---

## Pre-Activity: Understanding Cursor.AI Agent

### Activity 1: Research and Reflection

**Before starting, research and reflect on**:

1. **What is an AI agent?** (vs. an AI assistant)
   _______________________________________________________________________
   _______________________________________________________________________

2. **What is Cursor.AI Agent and how does it differ from other AI tools?**
   _______________________________________________________________________
   _______________________________________________________________________

3. **What are the three interface modes in Cursor.AI?** (Chat, Composer, Agent)
   _______________________________________________________________________
   _______________________________________________________________________

4. **What is "context" in Cursor.AI and why is it important?**
   _______________________________________________________________________
   _______________________________________________________________________

### Activity 2: Compare AI Tools

**If you've used other AI tools, compare them**:

| Feature | ChatGPT/Copilot | Cursor.AI Agent |
|---------|----------------|-----------------|
| Autonomy | | |
| Multi-file editing | | |
| Context awareness | | |
| Task orchestration | | |
| Best for... | | |

**Your observations**:
_______________________________________________________________________
_______________________________________________________________________

---

## Activity 3: Cursor.AI Installation and Setup

### Step 1: Install Cursor.AI

**If not already installed**:

1. **Download**:
   - [ ] Visit https://cursor.com/
   - [ ] Download for your operating system
   - [ ] Run the installer

2. **Initial Setup**:
   - [ ] Create account (or sign in)
   - [ ] Complete initial configuration
   - [ ] Enable agent capabilities
   - [ ] Set up authentication

3. **Verify Installation**:
   - [ ] Cursor.AI opens successfully
   - [ ] Can access agent mode
   - [ ] Can open/create files
   - [ ] Agent features available

**Installation issues encountered**:
_______________________________________________________________________
_______________________________________________________________________

### Step 2: Explore Cursor.AI Interface Modes

**Try each interface mode**:

1. **Chat Mode** (`Cmd/Ctrl + L`):
   - [ ] Open Chat mode
   - [ ] Ask a question about code
   - [ ] Get code explanation
   - [ ] Understand Chat capabilities

2. **Composer Mode** (`Cmd/Ctrl + I`):
   - [ ] Open Composer mode
   - [ ] Request multi-file creation
   - [ ] See how Composer works
   - [ ] Understand Composer capabilities

3. **Agent Mode** (in Composer):
   - [ ] Enable Agent Mode in Composer
   - [ ] Understand Agent Mode capabilities
   - [ ] See how Agent Mode differs from Composer
   - [ ] Understand when to use each mode

### Step 3: Configure Workspace

**Set up your workspace**:

1. **Workspace Configuration**:
   - [ ] Create `.cursorrules` file
   - [ ] Set project-specific agent rules
   - [ ] Configure agent behavior
   - [ ] Understand `.cursorrules` purpose

**Configuration notes**:
_______________________________________________________________________
_______________________________________________________________________

---

## Activity 4: GitHub Repository Setup

### Step 1: Create Repository

**On GitHub**:

1. **Create New Repository**:
   - [ ] Click "New repository"
   - [ ] Repository name: `ai-agent-workshop-[your-project]`
   - [ ] Description: Brief description
   - [ ] Initialize with README: Yes
   - [ ] Add .gitignore: Choose appropriate template

**Repository details**:
- **Name**: _______________________________________________________________________
- **URL**: _______________________________________________________________________

### Step 2: Clone and Set Up Locally

**In terminal**:

```bash
# Clone repository
git clone [your-repo-url]
cd ai-agent-workshop-[your-project]

# Create project structure
mkdir -p src tests docs
touch .cursorrules README.md
```

- [ ] Repository cloned
- [ ] Project structure created
- [ ] Ready for agent workflows

### Step 3: Configure .cursorrules

**Create `.cursorrules` file**:

```markdown
# Cursor.AI Agent Configuration

You are an expert Python developer working on a software development project.

## Guidelines
- Follow PEP 8 style guidelines
- Write comprehensive docstrings
- Include type hints
- Write tests for all new code
- Maintain code consistency
- Follow existing patterns

## Code Style
- Use meaningful variable names
- Keep functions focused and small
- Add comments for complex logic
- Follow Python best practices

## Testing
- Write tests for all functions
- Use pytest for testing
- Aim for good test coverage
- Test edge cases
```

- [ ] .cursorrules created
- [ ] Agent rules defined
- [ ] Committed to repository

---

## Activity 5: Your First Agent Task

### Task: Create Simple Multi-File Package

**Use Cursor.AI Agent to create**:

1. **Open Cursor.AI** in your project directory

2. **Open Composer** (`Cmd/Ctrl + I`) and **Enable Agent Mode** (toggle in Composer)

3. **Provide Task to Agent**:
   ```
   Create a Python package called "calculator" with:
   - A calculator.py module with add, subtract, multiply, divide functions
   - A test_calculator.py file with tests for all functions  
   - A README.md with usage examples
   - All files should be well-documented and follow Python best practices
   ```

4. **Observe Agent Behavior**:
   - [ ] Agent creates multiple files
   - [ ] Agent maintains consistency
   - [ ] Agent handles dependencies
   - [ ] Agent writes documentation

5. **Review Agent Output**:
   - [ ] All files created correctly
   - [ ] Code follows best practices
   - [ ] Tests are comprehensive
   - [ ] Documentation is clear

**Agent Output Review**:

**Files Created**:
- [ ] calculator.py
- [ ] test_calculator.py
- [ ] README.md

**Code Quality**:
- [ ] Functions work correctly
- [ ] Error handling present
- [ ] Documentation complete
- [ ] Tests pass

**Issues Found**:
_______________________________________________________________________
_______________________________________________________________________

**Resolutions**:
_______________________________________________________________________
_______________________________________________________________________

### Step 6: Test and Validate

**Run tests**:
```bash
# Install if needed
pip install pytest  # or your test framework

# Run tests
pytest test_calculator.py  # or python -m pytest
```

**Test Results**:
- [ ] All tests pass
- [ ] Code runs without errors
- [ ] Functions work as expected

**Save to**: `src/calculator/` (or appropriate location)

- [ ] Agent task completed
- [ ] Output reviewed and validated
- [ ] Committed to repository

---

## Activity 6: Document Agent Process

### Create Agent Activity Log

**File**: `docs/agent-activity-log.md`

**Template**:
```markdown
# Agent Activity Log

## Day 1 - First Agent Task

### Task: Create Calculator Package
**Agent Used**: Cursor.AI Agent
**Mode**: Agent Mode (in Composer)
**Duration**: [Time taken]

### Agent Actions
1. [Action 1]
2. [Action 2]
3. [Action 3]

### Files Created/Modified
- calculator.py
- test_calculator.py
- README.md

### Agent Behavior Observations
- [What worked well]
- [What didn't work]
- [Surprises]

### Review and Validation
- [Issues found]
- [Fixes applied]
- [Final status]

### Lessons Learned
- [Key insights]
- [What to do differently]
- [Best practices identified]
```

- [ ] Activity log created
- [ ] First entry documented
- [ ] Committed to repository

---

## Activity 7: Reflection

### Write Your Reflection

**Create**: `docs/reflection-day1.md`

**Answer** (aim for 1 page):

1. **How can Cursor.AI Agent enhance your software development workflow?**
   - What specific benefits do you see?
   - What challenges do you anticipate?
   - How is this different from using AI assistants like ChatGPT or Copilot?

2. **What excites you most about using Cursor.AI Agent?**
   - Which capabilities interest you most?
   - What problems do you hope to solve?
   - What types of projects would benefit?

3. **What concerns or challenges do you anticipate?**
   - What might be difficult?
   - What will you need to be careful about?
   - How will you ensure quality?

4. **How do you plan to use Cursor.AI Agent in your work?**
   - What types of projects?
   - What features will you focus on?
   - What workflows will you develop?

**Your reflection**:
_______________________________________________________________________
_______________________________________________________________________
_______________________________________________________________________
_______________________________________________________________________

- [ ] Reflection document created
- [ ] Saved in `docs/reflection-day1.md`
- [ ] Committed to repository

---

## Deliverable Checklist

- [ ] **Cursor.AI installed and configured**
  - Installation complete
  - Agent capabilities enabled
  - Settings configured

- [ ] **GitHub repository created**
  - Repository exists on GitHub
  - Cloned locally
  - Project structure created

- [ ] **Agent configuration**
  - .cursorrules file created
  - Agent rules defined
  - Committed to repository

- [ ] **First agent task completed**
  - Multi-file package created
  - Agent output reviewed
  - Tests pass
  - Committed to repository

- [ ] **Documentation**
  - Agent activity log started
  - Reflection document created
  - All committed to repository

- [ ] **All work committed and pushed**
  - All files committed
  - Pushed to GitHub
  - Verified on GitHub

---

## Reflection Questions

1. **What was the most valuable thing you learned today?**
   _______________________________________________________________________
   _______________________________________________________________________

2. **What surprised you about agent behavior?**
   _______________________________________________________________________
   _______________________________________________________________________

3. **How is Cursor.AI Agent different from AI assistants like ChatGPT or Copilot?**
   _______________________________________________________________________
   _______________________________________________________________________

4. **What are the three interface modes in Cursor.AI and when would you use each?**
   _______________________________________________________________________
   _______________________________________________________________________

5. **How confident do you feel about using Cursor.AI Agent for software development?**
   - [ ] Very confident
   - [ ] Somewhat confident
   - [ ] Neutral
   - [ ] Somewhat uncertain
   - [ ] Very uncertain

5. **What are you most looking forward to in Day 2?**
   _______________________________________________________________________
   _______________________________________________________________________

---

## Troubleshooting

### Common Issues

**Cursor.AI Agent not working**:
- Check agent capabilities are enabled (may require subscription)
- Verify account has agent access
- Check that you're using Agent Mode in Composer
- Restart Cursor.AI

**Agent creates incorrect code**:
- Review agent prompt clarity
- Check .cursorrules configuration
- Provide more context using @-mentions
- Break complex tasks into smaller ones

**Multi-file coordination issues**:
- Ensure codebase is indexed (automatic when you open project)
- Use @-mentions to reference related files
- Provide clear context about file relationships
- Review agent output carefully

**Issues encountered**:
_______________________________________________________________________
_______________________________________________________________________

**Resolution**:
_______________________________________________________________________
_______________________________________________________________________

---

## Additional Resources

### Official Documentation
- **[Cursor.AI Agent Documentation](https://docs.cursor.com/agent/overview)**: Complete agent guide
- **[Cursor.AI Composer Guide](https://docs.cursor.com/composer)**: Multi-file editing
- **[Cursor.AI Getting Started](https://docs.cursor.com/getting-started)**: Setup and basics
- **[Cursor.AI Learning Path](https://cursor.com/learn)**: Interactive learning
- **[Cursor 2.0 Multi-Agent](https://cursor.com/changelog/2-0)**: Multi-agent features

### Video Tutorials
- **[Cursor Agent Tutorials](https://www.youtube.com/results?search_query=cursor+agent+tutorial)**: YouTube tutorials
- **[Cursor AI Beginners](https://www.youtube.com/results?search_query=cursor+ai+beginners)**: Beginner guides

### Community Resources
- **[r/cursor on Reddit](https://www.reddit.com/r/cursor/)**: Community discussions
- **[Cursor.AI Blog](https://cursor.com/blog)**: Latest updates and tips

### Related Topics
- **[Git Documentation](https://git-scm.com/doc)**: Version control
- **[GitHub Guides](https://guides.github.com/)**: GitHub workflows
- **[Markdown Guide](https://www.markdownguide.org/)**: Markdown formatting

---

## Next Steps

**Before Day 2**:
- [ ] Complete all activities above
- [ ] Commit and push all work
- [ ] Review Day 2 lesson preview
- [ ] Read Cursor.AI agent documentation
- [ ] Think about agent roles for your project

**Day 2 Preview**: Cursor.AI Agent Deep Dive
- Interface modes (Chat, Composer, Agent) in detail
- `.cursorrules` configuration deep dive
- @-mention system and context management
- Effective prompting strategies
- Agent workflow patterns

---

**Great work completing Day 1!** You've set up your environment and executed your first agent task. Tomorrow, we'll dive deep into Cursor.AI agent capabilities. 🚀
