class AdaptiveLearningEngine:

    def __init__(self):

        self.thresholds = {
            "remedial": 40,
            "practice": 60,
            "reinforcement": 75,
            "advanced": 90
        }

    # =========================================
    # DETERMINE LEARNING STRATEGY
    # =========================================

    def determine_strategy(self, assessment_score=None):

        if assessment_score is None:

            return {
                "strategy": "assessment_required",
                "learning_level": "Not Evaluated",
                "priority": "High",
                "action": "Complete a SkillProof assessment."
            }

        score = max(0, min(100, float(assessment_score)))

        if score < self.thresholds["remedial"]:

            return {
                "strategy": "remedial_learning",
                "learning_level": "Beginner",
                "priority": "Critical",
                "action": "Relearn the fundamentals with guided examples and exercises."
            }

        elif score < self.thresholds["practice"]:

            return {
                "strategy": "focused_practice",
                "learning_level": "Developing",
                "priority": "High",
                "action": "Practice weak concepts with targeted exercises."
            }

        elif score < self.thresholds["reinforcement"]:

            return {
                "strategy": "reinforcement",
                "learning_level": "Intermediate",
                "priority": "Medium",
                "action": "Strengthen understanding through practical projects and reassessment."
            }

        elif score < self.thresholds["advanced"]:

            return {
                "strategy": "advanced_learning",
                "learning_level": "Proficient",
                "priority": "Low",
                "action": "Explore advanced concepts and real-world implementation."
            }

        else:

            return {
                "strategy": "mastery_challenge",
                "learning_level": "Advanced",
                "priority": "Low",
                "action": "Attempt advanced challenges and demonstrate mastery through projects."
            }

    # =========================================
    # GENERATE ADAPTIVE RECOMMENDATIONS
    # =========================================

    def generate_recommendations(
        self,
        competency_analysis,
        performance_analysis,
        learning_path
    ):

        recommendations = []

        performance_skills = {
            item["skill"]: item
            for item in performance_analysis.get("skill_insights", [])
        }

        for item in competency_analysis.get("skills", []):

            skill = item["skill"]

            performance = performance_skills.get(skill)

            if performance:

                strategy = self.determine_strategy(
                    performance["latest_score"]
                )

            else:

                strategy = self.determine_strategy()

            recommendations.append({

                "skill": skill,

                "assessment_score": (
                    performance["latest_score"]
                    if performance else None
                ),

                "trend": (
                    performance["trend"]
                    if performance else "Not Assessed"
                ),

                **strategy

            })

        # Add missing career skills to the learning plan.

        existing = {
            item["skill"].lower()
            for item in recommendations
        }

        for skill in learning_path.get("recommended_order", []):

            if skill.lower() in existing:
                continue

            recommendations.append({

                "skill": skill,

                "assessment_score": None,

                "trend": "Not Assessed",

                **self.determine_strategy()

            })

        # Sort by priority.

        priority_order = {
            "Critical": 0,
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        recommendations.sort(
            key=lambda item: priority_order.get(
                item["priority"], 4
            )
        )

        return {
            "total_recommendations": len(recommendations),
            "recommendations": recommendations
        }