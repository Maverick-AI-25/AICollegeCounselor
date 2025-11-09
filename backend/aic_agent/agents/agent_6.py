from google.adk.agents.llm_agent import Agent

def get_summer_strategy(student_profile: dict) -> list[str]:
    """
    Performs a Junior year gap analysis and recommends 3 high-impact summer
    actions.

    Args:
        student_profile: A dictionary containing the student's profile
            information.

    Returns:
        A list of strings, where each string is a summer strategy
        recommendation.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to generate the recommendations.
    return [
        "Take a summer course at a local college.",
        "Volunteer for a cause you care about.",
        "Get a part-time job.",
    ]

agent_6 = Agent(
    model='gemini-1.5-flash',
    name='agent_6',
    description='Performs a Junior year gap analysis and recommends 3 high-impact summer actions.',
    instruction='Use the get_summer_strategy tool to get summer strategy recommendations.',
    tools=[get_summer_strategy],
)
