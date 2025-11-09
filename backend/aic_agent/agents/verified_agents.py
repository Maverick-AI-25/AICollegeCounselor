from .agent_4 import agent_4
from .agent_5 import agent_5
from .agent_6 import agent_6
from .agent_13 import agent_13

def create_verified_application_strategy(college: str, student_profile: dict) -> str:
    """
    Creates a personalized application strategy for a specific college and
    verifies it with Agent 13.

    Args:
        college: The name of the college.
        student_profile: A dictionary containing the student's profile
            information.

    Returns:
        A string containing the personalized application strategy, or an error
        message if the strategy is not approved.
    """
    # Call Agent 4 to create the strategy
    strategy = agent_4.run(college=college, student_profile=student_profile)

    # Call Agent 13 to verify the strategy
    is_approved = agent_13.run(agent_output=strategy)

    if is_approved:
        return strategy
    else:
        return "The application strategy could not be verified. Please try again."

def create_verified_essay_feedback(essay_draft: str) -> str:
    """
    Provides brainstorming and iterative feedback on an essay draft and
    verifies it with Agent 13.

    Args:
        essay_draft: The essay draft to provide feedback on.

    Returns:
        A string containing the feedback, or an error message if the
        feedback is not approved.
    """
    # Call Agent 5 to get the feedback
    feedback = agent_5.run(essay_draft=essay_draft)

    # Call Agent 13 to verify the feedback
    is_approved = agent_13.run(agent_output=feedback)

    if is_approved:
        return feedback
    else:
        return "The essay feedback could not be verified. Please try again."

def create_verified_summer_strategy(student_profile: dict) -> list[str]:
    """
    Performs a Junior year gap analysis and recommends 3 high-impact summer
    actions, and verifies the recommendations with Agent 13.

    Args:
        student_profile: A dictionary containing the student's profile
            information.

    Returns:
        A list of strings, where each string is a summer strategy
        recommendation, or an error message if the recommendations are not
        approved.
    """
    # Call Agent 6 to get the recommendations
    recommendations = agent_6.run(student_profile=student_profile)

    # Call Agent 13 to verify the recommendations
    is_approved = agent_13.run(agent_output=recommendations)

    if is_approved:
        return recommendations
    else:
        return ["The summer strategy recommendations could not be verified. Please try again."]
