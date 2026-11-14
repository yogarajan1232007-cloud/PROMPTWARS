from intelligence.career_matcher import CareerMatcher


class CareerAgent:

    def __init__(self):
        self.matcher = CareerMatcher()

    def analyze(self, learner_skills, target_career=None):

        career_rankings = self.matcher.match_careers(
            learner_skills
        )

        target_analysis = None

        if target_career:
            for career in career_rankings:

                if career["career"].lower() == target_career.lower():
                    target_analysis = career
                    break

        return {
            "career_rankings": career_rankings,
            "top_career": career_rankings[0] if career_rankings else None,
            "target_career": target_analysis
        }