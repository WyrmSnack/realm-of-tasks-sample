# Day 10: Full-Stack Development with Cursor.AI

## Learning Objectives

By the end of this lesson, you will be able to:
- Build complete full-stack applications with Cursor.AI Agent
- Coordinate frontend and backend development (human-guided)
- Integrate database operations effectively
- Develop RESTful APIs with the agent
- Create frontend components that consume APIs
- Deploy full-stack applications

## Overview

Today we bring everything together to build complete full-stack applications. You'll learn to coordinate frontend and backend development, integrate databases, create APIs, build frontend components, and deploy applications using Cursor.AI Agent effectively.

## Morning Session: Full-Stack Architecture

### Full-Stack Development Patterns

**Pattern 1: Backend-First Development**
- Build backend API first
- Test API independently
- Build frontend to consume API
- Integrate and test end-to-end

**Pattern 2: API Contract-First**
- Design API contract
- Build backend to contract
- Build frontend to contract
- Integrate when both ready

**Pattern 3: Database-Driven Development**
- Design database schema first
- Generate models from schema
- Build API on models
- Build frontend on API

### Full-Stack Architecture Example

**Project**: Task Management Application

**Architecture**:
```
Frontend (React)
    ↓ HTTP/REST
Backend API (Node.js/Express)
    ↓ ORM
Database (PostgreSQL)
```

**Components**:
- **Frontend**: React with TypeScript
- **Backend**: Node.js with Express
- **Database**: PostgreSQL with Prisma
- **Authentication**: JWT
- **State Management**: React Context/Redux

## Backend Development with Agent

### API Development Workflow

**Step 1: Database Schema**
```
Agent creates Prisma schema
→ You run: npx prisma generate
→ Agent uses generated types
```

**Step 2: Models and Services**
```
Agent creates models
→ Agent creates services
→ Agent implements business logic
```

**Step 3: API Endpoints**
```
Agent creates routes
→ Agent implements endpoints
→ Agent adds validation
→ Agent handles errors
```

**Step 4: Testing**
```
Agent writes tests
→ You run tests
→ Agent fixes issues
→ Tests pass
```

### Backend Example

**Task**: Create Task Management API

**Agent Workflow**:
```
Context:
- Database: @prisma/schema.prisma
- Pattern: Follow @routes/example.ts structure
- Auth: @middleware/auth.ts

Task: Create task management API

Steps:
1. Create Task model in Prisma schema
2. Generate Prisma client
3. Create task service with CRUD operations
4. Create task routes (GET, POST, PUT, DELETE)
5. Add authentication middleware
6. Add input validation
7. Write comprehensive tests
8. Update API documentation

Success Criteria:
- [ ] All endpoints working
- [ ] Authentication required
- [ ] Validation in place
- [ ] Tests passing
- [ ] Documentation updated
```

## Frontend Development with Agent

### Frontend Development Workflow

**Step 1: Component Structure**
```
Agent creates component structure
→ Agent implements components
→ Agent adds styling
```

**Step 2: State Management**
```
Agent sets up state management
→ Agent implements state logic
→ Agent connects to API
```

**Step 3: User Interactions**
```
Agent implements interactions
→ Agent handles user input
→ Agent manages form state
```

**Step 4: API Integration**
```
Agent creates API client
→ Agent implements API calls
→ Agent handles responses
→ Agent manages errors
```

### Frontend Example

**Task**: Create Task List Component

**Agent Workflow**:
```
Context:
- API: @api/tasks.ts (backend API)
- Pattern: Follow @components/example.tsx structure
- State: @context/AppContext.tsx

Task: Create task list component

Steps:
1. Create TaskList component
2. Implement API client for tasks
3. Add state management
4. Implement task display
5. Add task actions (add, edit, delete)
6. Handle loading and error states
7. Add styling
8. Write component tests

Success Criteria:
- [ ] Component renders tasks
- [ ] Can add new tasks
- [ ] Can edit tasks
- [ ] Can delete tasks
- [ ] Loading states work
- [ ] Error handling works
- [ ] Tests passing
```

## Afternoon Session: Frontend-Backend Coordination

### Coordination Strategies

**Strategy 1: Sequential Development**
- Build backend first
- Test backend independently
- Build frontend second
- Integrate and test

**Strategy 2: Parallel Development**
- Design API contract
- Build backend and frontend in parallel
- Mock API during frontend development
- Integrate when both ready

**Strategy 3: Iterative Integration**
- Build feature end-to-end
- Test integration frequently
- Refine based on results
- Continuous integration

### Coordination Workflow

**Example: User Authentication Feature**

**Phase 1: Backend**
```
Agent creates:
- User model
- Auth routes (login, register, logout)
- JWT token generation
- Password hashing
- Authentication middleware
```

**Phase 2: Frontend**
```
Agent creates:
- Login form component
- Register form component
- Auth context/state
- API client for auth
- Protected route component
```

**Phase 3: Integration**
```
Agent connects:
- Frontend forms to backend API
- Token storage and management
- Protected routes
- Error handling
- Success flows
```

**Phase 4: Testing**
```
Agent writes:
- Backend API tests
- Frontend component tests
- Integration tests
- E2E tests
```

## Database Integration

### Database Development Patterns

**Pattern 1: Schema Design**
- Design complete schema
- Agent creates Prisma schema
- Generate models
- Create migrations

**Pattern 2: Model Development**
- Agent creates models
- Agent defines relationships
- Agent adds validations
- Generate migrations

**Pattern 3: Query Optimization**
- Agent writes queries
- Optimize for performance
- Add indexes
- Test query performance

### Database Workflow Example

**Task**: Add User Profile Feature

**Agent Workflow**:
```
1. Update Prisma schema:
   - Add Profile model
   - Define User-Profile relationship
   - Add fields (bio, avatar, etc.)

2. Generate Prisma client:
   → npx prisma generate

3. Create migration:
   → npx prisma migrate dev

4. Update backend:
   - Create profile service
   - Add profile routes
   - Implement profile operations

5. Update frontend:
   - Create profile component
   - Add profile form
   - Connect to API
```

## Complete Full-Stack Example

### Project: Blog Application

**Architecture**:
- **Frontend**: React with TypeScript
- **Backend**: Node.js with Express
- **Database**: PostgreSQL with Prisma
- **Authentication**: JWT
- **File Storage**: Local/S3

**Development Phases**:

**Phase 1: Setup**
```
Agent creates:
- Project structure
- Database schema
- Basic API structure
- Frontend structure
```

**Phase 2: Authentication**
```
Agent implements:
- User model and auth
- Login/register API
- Auth frontend components
- Protected routes
```

**Phase 3: Blog Features**
```
Agent implements:
- Post model and API
- Post CRUD operations
- Post list and detail components
- Post creation/editing
```

**Phase 4: Advanced Features**
```
Agent implements:
- Comments system
- Categories/tags
- Search functionality
- File uploads
```

**Phase 5: Polish**
```
Agent adds:
- Styling and UI improvements
- Error handling
- Loading states
- Documentation
```

## Deployment Workflows

### Deployment Patterns

**Pattern 1: Traditional Deployment**
- Build application
- Deploy to server
- Configure environment
- Start services

**Pattern 2: Container Deployment**
- Create Dockerfile
- Build container
- Deploy to container platform
- Configure services

**Pattern 3: Platform-as-a-Service**
- Deploy to PaaS (Heroku, Vercel, etc.)
- Configure environment
- Automatic deployments
- Managed services

### Deployment Example

**Task**: Deploy Blog Application

**Agent Workflow**:
```
1. Create deployment configuration:
   - Dockerfile
   - docker-compose.yml
   - Environment variables
   - Build scripts

2. Set up CI/CD:
   - GitHub Actions workflow
   - Build and test
   - Deploy on merge

3. Configure production:
   - Environment variables
   - Database connection
   - API keys
   - Domain configuration

4. Deploy:
   - Build application
   - Deploy to platform
   - Verify deployment
   - Monitor application
```

## Best Practices

### 1. API Design
- Follow RESTful principles
- Use consistent naming
- Version APIs
- Document thoroughly

### 2. Frontend-Backend Coordination
- Define API contracts
- Use TypeScript for type safety
- Handle errors gracefully
- Test integration points

### 3. Database Management
- Design schema carefully
- Use migrations
- Optimize queries
- Monitor performance

### 4. Deployment
- Use environment variables
- Secure secrets
- Monitor applications
- Plan for scaling

## Common Challenges and Solutions

**Challenge 1: API Contract Mismatch**
- **Problem**: Frontend and backend don't match
- **Solution**: Define contract first, use TypeScript, validate at runtime

**Challenge 2: State Synchronization**
- **Problem**: Frontend and backend state out of sync
- **Solution**: Use proper state management, refresh when needed

**Challenge 3: Error Handling**
- **Problem**: Errors not handled properly
- **Solution**: Implement error handling at all layers, provide user feedback

**Challenge 4: Performance**
- **Problem**: Application is slow
- **Solution**: Optimize queries, use caching, lazy load components

## Resources and Next Steps

### Essential Resources

**Full-Stack Development**:
- **[RESTful API Design](https://restfulapi.net/)**: API design best practices
- **[React Documentation](https://react.dev/)**: React frontend framework
- **[Node.js Documentation](https://nodejs.org/docs/)**: Node.js backend runtime
- **[Express.js Guide](https://expressjs.com/en/guide/routing.html)**: Express.js framework
- **[Prisma Documentation](https://www.prisma.io/docs)**: Database ORM
- **[Next.js Documentation](https://nextjs.org/docs)**: Full-stack React framework

**Frontend-Backend Coordination**:
- **[API Integration Patterns](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)**: Fetch API and HTTP requests
- **[State Management](https://react.dev/learn/managing-state)**: React state management
- **[TypeScript for APIs](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html)**: Type-safe API integration

**Database Integration**:
- **[PostgreSQL Documentation](https://www.postgresql.org/docs/)**: Database reference
- **[Database Migrations](https://www.prisma.io/docs/concepts/components/prisma-migrate)**: Migration strategies
- **[Query Optimization](https://www.postgresql.org/docs/current/performance-tips.html)**: Performance optimization

**Deployment Strategies**:
- **[Docker Documentation](https://docs.docker.com/)**: Containerization
- **[Vercel Documentation](https://vercel.com/docs)**: Frontend deployment
- **[Railway Documentation](https://docs.railway.app/)**: Backend deployment
- **[Heroku Documentation](https://devcenter.heroku.com/)**: Platform-as-a-Service

### Today's Deliverables

1. **Full-Stack Application**:
   - Built complete application
   - Frontend and backend integrated
   - Database connected
   - Deployed (if applicable)

2. **Development Workflow**:
   - Documented workflow
   - Explained coordination
   - Created examples
   - Validated approach

### Preparation for Week 3

- Review advanced patterns
- Think about production workflows
- Explore optimization techniques
- Read about framework integration

## Summary and Key Takeaways

**Today you learned**:
- How to build full-stack applications with Cursor.AI Agent
- Frontend-backend coordination strategies
- Database integration patterns
- API development workflows
- Deployment strategies

**Key principles to remember**:
1. Design API contracts first
2. Coordinate frontend and backend development
3. Integrate databases effectively
4. Test integration points thoroughly
5. Plan for deployment from start

**Next steps**:
- Complete Day 10 worksheet
- Build full-stack application
- Test integration
- Prepare for Week 3 on advanced patterns

---

**Congratulations!** You've completed Week 2 and mastered advanced Cursor.AI Agent patterns. Next week, we'll focus on advanced patterns, framework integration, and production-ready development.
