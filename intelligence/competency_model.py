class CompetencyModel:

    def __init__(self):

        self.thresholds = {
            "beginner": 40,
            "developing": 60,
            "proficient": 80,
            "advanced": 90
        }

    def evaluate(
        self,
        skill,
        assessment_score=None,
        project_evidence=False,
        claimed=False
    ):

        if assessment_score is None:

            if project_evidence:
                status = "Project Supported"

            elif claimed:
                status = "Self Claimed"

            else:
                status = "Unverified"

            return {
                "skill": skill,
                "assessment_score": None,
                "competency_level": "Not Evaluated",
                "verification_status": status,
                "requires_assessment": True
            }

        score = max(0, min(100, float(assessment_score)))

        if score >= self.thresholds["advanced"]:
            level = "Advanced"

        elif score >= self.thresholds["proficient"]:
            level = "Proficient"

        elif score >= self.thresholds["developing"]:
            level = "Developing"

        else:
            level = "Beginner"

        return {
            "skill": skill,
            "assessment_score": score,
            "competency_level": level,
            "verification_status": "Assessment Evaluated",
            "requires_assessment": False
        }