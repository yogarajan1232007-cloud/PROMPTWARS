from intelligence.competency_model import CompetencyModel


class CompetencyAgent:

    def __init__(self):
        self.model = CompetencyModel()

    def evaluate_skills(self, skills, assessment_scores=None):

        assessment_scores = assessment_scores or {}
        results = []

        for item in skills:

            skill = item["skill"]

            result = self.model.evaluate(
                skill=skill,
                assessment_score=assessment_scores.get(skill),
                project_evidence=item.get("project_evidence", False),
                claimed=item.get("claimed", False)
            )

            results.append({
                **item,
                **result
            })

        return {
            "skills": results,
            "total_skills": len(results),
            "requires_assessment": sum(
                item["requires_assessment"]
                for item in results
            )
        }