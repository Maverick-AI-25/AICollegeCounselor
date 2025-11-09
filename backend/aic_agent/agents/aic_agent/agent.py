from google.adk.agents.llm_agent import Agent
from ..agent_1 import agent_1
from ..agent_2 import agent_2
from ..agent_3 import agent_3
from ..agent_7 import agent_7
from ..agent_8 import agent_8
from ..agent_9 import agent_9
from ..agent_10 import agent_10
from ..agent_11 import agent_11
from ..verified_agents import (
    create_verified_application_strategy,
    create_verified_essay_feedback,
    create_verified_summer_strategy,
)

root_agent = Agent(
    model='gemini-1.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge. If the user asks for a 4-year plan, use agent_1. If the user asks for help with their CV, use agent_2. If the user asks for college selection criteria, use agent_3. If the user asks for an application strategy, use the create_verified_application_strategy tool. If the user asks for essay feedback, use the create_verified_essay_feedback tool. If the user asks for a summer strategy, use the create_verified_summer_strategy tool. If the user asks for LoR strategy, use agent_7. If the user asks for scholarships, use agent_8. If the user asks for interview questions, use agent_9. If the user asks for an application review, use agent_10. If the user asks for waitlist strategy, use agent_11.',
    tools=[
        agent_1,
        agent_2,
        agent_3,
        create_verified_application_strategy,
        create_verified_essay_feedback,
        create_verified_summer_strategy,
        agent_7,
        agent_8,
        agent_9,
        agent_10,
        agent_11,
    ],
)
