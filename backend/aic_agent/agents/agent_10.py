from google.adk.agents.llm_agent import Agent

def review_application(application: dict) -> str:
    """
    Reviews the entire application for narrative consistency.

    Args:
        application: A dictionary containing the student's entire
            application.

    Returns:
        A string containing the application review.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to review the application.
    return "This is a sample review of your application."

agent_10 = Agent(
    model='gemini-1.5-flash',
    name='agent_10',
    description='A "final check" agent that reviews the entire application for narrative consistency.',
    instruction='Use the review_application tool to review the user\'s application.',
    tools=[review_application],
)
