import json
from pathlib import Path


class CareerMatcher:

    def __init__(self):
        data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "career_skills.json"
        )

        with open(data_path, "r", encoding="utf-8") as file:
            self.career_data = json.load(file)

    def normalize(self, skill):
        return skill.strip().lower()

    def match_careers(self, learner_skills):

        learner_map = {
            self.normalize(item["skill"]): item
            for item in learner_skills
        }

        results = []

        for career, career_info in self.career_data.items():

            required_skills = career_info["skills"]

            total_score = 0
            matched_skills = []
            partial_skills = []
            missing_skills = []

            for skill in required_skills:

                evidence = learner_map.get(self.normalize(skill))

                if evidence is None:
                    missing_skills.append(skill)
                    continue

                assessment = evidence.get("assessment_score")

                if assessment is not None:
                    score = max(0, min(100, float(assessment))) / 100
                    matched_skills.append(skill)

                elif evidence.get("project_evidence"):
                    score = 0.45
                    partial_skills.append(skill)

                elif evidence.get("claimed"):
                    score = 0.20
                    partial_skills.append(skill)

                elif evidence.get("semantic_candidate"):
                    score = 0.10
                    partial_skills.append(skill)

                else:
                    score = 0
                    missing_skills.append(skill)

                total_score += score

            total_required = len(required_skills)

            compatibility = (
                total_score / total_required * 100
                if total_required else 0
            )

            coverage = (
                (len(matched_skills) + len(partial_skills))
                / total_required * 100
                if total_required else 0
            )

            results.append({
                "career": career,
                "compatibility": round(compatibility, 2),
                "total_required": total_required,
                "verified_skills": matched_skills,
                "partial_skills": partial_skills,
                "missing_skills": missing_skills,
                "skill_coverage": round(coverage, 2)
            })

        results.sort(
            key=lambda item: item["compatibility"],
            reverse=True
        )

        return results

    def analyze_career(self, career, learner_skills):

        results = self.match_careers(learner_skills)

        for result in results:
            if result["career"] == career:
                return result

        raise ValueError(f"Career '{career}' not found.")