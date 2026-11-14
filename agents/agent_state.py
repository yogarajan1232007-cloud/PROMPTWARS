from typing import TypedDict, Any


class LearnerAgentState(TypedDict, total=False):

    # Learner information
    learner_id: int
    learner_profile: dict

    # Learner evidence
    project_descriptions: list
    claimed_skills: list
    assessment_scores: dict

    # Agent outputs
    discovery_results: dict
    competency_analysis: dict
    career_analysis: dict
    performance_analysis: dict
    learning_path: dict
    adaptive_analysis: dict

    # AI learning
    learning_content: dict
    generate_learning_content: bool
    deep_learning_analysis: dict

    # Mentor output
    mentor_guidance: dict

    # Final output
    final_recommendations: list

    # Error tracking
    errors: list