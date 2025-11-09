from google.adk.agents.llm_agent import Agent

def get_interview_questions(school: str) -> list[str]:
    """
    Provides school-specific mock questions and feedback.

    Args:
        school: The name of the school.

    Returns:
        A list of strings, where each string is a mock interview question.
    """
    # This is a placeholder implementation. A real implementation would use an
    # LLM to generate the questions.
    return [
        f"Why are you interested in {school}?",
        "Tell me about a time you faced a challenge.",
        "What are your academic strengths and weaknesses?",
    ]

agent_9 = Agent(
    model='gemini-1.5-flash',
    name='agent_9',
    description='Provides school-specific mock questions and feedback.',
    instruction='Use the get_interview_questions tool to get mock interview questions for a given school.',
    tools=[get_interview_questions],
)
