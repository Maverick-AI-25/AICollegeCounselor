from google.adk.agents.llm_agent import Agent

def distill_cv(raw_experiences: list[str]) -> str:
    """
    Converts a list of raw experiences into a structured CV.

    Args:
        raw_experiences: A list of strings, where each string is a raw
            experience.

    Returns:
        A string containing the structured CV.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to generate the CV.
    cv = "## Professional Experience\n\n"
    for experience in raw_experiences:
        cv += f"* {experience}\n"
    return cv

agent_2 = Agent(
    model='gemini-1.5-flash',
    name='agent_2',
    description='Converts raw experiences into a structured CV.',
    instruction='Use the distill_cv tool to convert the user\'s raw experiences into a structured CV.',
    tools=[distill_cv],
)
