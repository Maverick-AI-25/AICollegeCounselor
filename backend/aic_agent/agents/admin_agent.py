from google.adk.agents.llm_agent import Agent
from .agent_12 import agent_12

admin_agent = Agent(
    model='gemini-1.5-flash',
    name='admin_agent',
    description='An admin-only agent.',
    instruction='You are an admin-only agent.',
    tools=[agent_12],
)
