from google.adk.agents.llm_agent import Agent

def get_lor_strategy() -> str:
    """
    Guides the user on "brag sheet" creation and who/how to ask for a letter
    of recommendation.

    Returns:
        A string containing the LoR strategy guidance.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to generate the guidance.
    return "Here is some guidance on how to ask for a letter of recommendation..."

agent_7 = Agent(
    model='gemini-1.5-flash',
    name='agent_7',
    description='Guides the user on "brag sheet" creation and who/how to ask for a letter of recommendation.',
    instruction='Use the get_lor_strategy tool to get guidance on LoR strategy.',
    tools=[get_lor_strategy],
)
