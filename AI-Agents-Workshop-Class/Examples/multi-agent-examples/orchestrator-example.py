"""
Example: Multi-Agent Orchestrator

This demonstrates a simple orchestrator coordinating multiple agents.
"""

class AgentOrchestrator:
    """Orchestrates multiple agents working on shared context."""
    
    def __init__(self):
        self.agents = {}
        self.task_queue = []
        self.completed_tasks = []
        self.shared_context = {}
    
    def register_agent(self, agent_id: str, agent):
        """Register an agent with the orchestrator."""
        self.agents[agent_id] = agent
        agent.set_orchestrator(self)
    
    def add_task(self, task):
        """Add a task to the queue."""
        self.task_queue.append(task)
    
    def assign_task(self, task, agent_id: str):
        """Assign a task to a specific agent."""
        if agent_id in self.agents:
            agent = self.agents[agent_id]
            result = agent.execute_task(task, self.shared_context)
            self.completed_tasks.append({
                "task": task,
                "agent": agent_id,
                "result": result
            })
            return result
        return None
    
    def update_context(self, updates: dict):
        """Update shared context."""
        self.shared_context.update(updates)
        # Notify all agents of context update
        for agent in self.agents.values():
            agent.on_context_update(updates)
    
    def get_context(self):
        """Get current shared context."""
        return self.shared_context.copy()

class Agent:
    """Base agent class."""
    
    def __init__(self, agent_id: str, capabilities: list):
        self.agent_id = agent_id
        self.capabilities = capabilities
        self.orchestrator = None
    
    def set_orchestrator(self, orchestrator):
        """Set the orchestrator."""
        self.orchestrator = orchestrator
    
    def execute_task(self, task, context):
        """Execute a task with given context."""
        # Agent-specific implementation
        pass
    
    def on_context_update(self, updates: dict):
        """Handle context updates."""
        # Agent-specific implementation
        pass

# Example usage
orchestrator = AgentOrchestrator()

# Register agents
frontend_agent = Agent("frontend", ["ui", "components"])
backend_agent = Agent("backend", ["api", "business_logic"])
database_agent = Agent("database", ["schema", "queries"])

orchestrator.register_agent("frontend", frontend_agent)
orchestrator.register_agent("backend", backend_agent)
orchestrator.register_agent("database", database_agent)

# Add tasks
orchestrator.add_task({"type": "create_api", "endpoint": "/users"})
orchestrator.add_task({"type": "create_ui", "component": "UserList"})

# Assign and execute
orchestrator.assign_task(orchestrator.task_queue[0], "backend")
orchestrator.assign_task(orchestrator.task_queue[1], "frontend")

"""
This demonstrates:
- Agent registration
- Task assignment
- Shared context management
- Agent coordination
"""

