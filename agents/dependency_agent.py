from intelligence.skill_dependency_graph import (
    SkillDependencyEngine
)


class DependencyAgent:

    def __init__(self):

        self.engine = SkillDependencyEngine()

    def create_learning_path(self, career, existing_skills):

        analysis = self.engine.analyze_skills(
            career,
            existing_skills
        )

        return {

            "career": career,

            "known_skills": analysis["known_skills"],

            "missing_skills": analysis["missing_skills"],

            "recommended_order": analysis["learning_order"],

            "completion_percentage": round(

                (
                    analysis["total_known"]
                    / analysis["total_required"]
                ) * 100,

                2
            )
        }