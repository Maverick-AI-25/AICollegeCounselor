from google.adk.agents.llm_agent import Agent

def get_selection_criteria(college: str, major: str) -> list[str]:
    """
    Gets the selection criteria for a specific college and major.

    Args:
        college: The name of the college.
        major: The name of the major.

    Returns:
        A list of strings, where each string is a selection criterion.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to research and find the selection criteria.
    return [
        f"Strong academic record, especially in subjects related to {major}.",
        "Demonstrated interest in the field.",
        "Strong letters of recommendation.",
    ]

agent_3 = Agent(
    model='gemini-1.5-flash',
    name='agent_3',
    description='Researches and stores selection criteria for specific college/major combos.',
    instruction='Use the get_selection_criteria tool to find the selection criteria for a given college and major.',
    tools=[get_selection_criteria],
)
