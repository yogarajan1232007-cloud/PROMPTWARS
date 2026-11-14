import re

from intelligence.competency_model import CompetencyModel


class SkillAnalyzer:

    def __init__(self):

        self.competency_model = CompetencyModel()

        self.skill_aliases = {
            "python": "Python",
            "react": "React",
            "react.js": "React",
            "reactjs": "React",
            "js": "JavaScript",
            "javascript": "JavaScript",
            "html": "HTML",
            "html5": "HTML",
            "css": "CSS",
            "css3": "CSS",
            "node.js": "Node.js",
            "nodejs": "Node.js",
            "express.js": "Express.js",
            "expressjs": "Express.js",
            "sql": "SQL",
            "mysql": "MySQL",
            "mongodb": "MongoDB",
            "git": "Git",
            "github": "Git",
            "fastapi": "FastAPI",
            "sqlite": "SQLite",
            "scikit-learn": "Scikit-learn",
            "sklearn": "Scikit-learn"
        }

    # ==================================
    # NORMALIZE CLAIMED SKILLS
    # ==================================

    def normalize_claimed_skills(self, claimed_skills):

        normalized = set()

        for raw_skill in claimed_skills:

            if not raw_skill:
                continue

            raw_skill = raw_skill.strip().lower()

            if raw_skill in self.skill_aliases:
                normalized.add(self.skill_aliases[raw_skill])
                continue

            # Split combined entries such as "python react"
            tokens = re.split(r"[,;/+&\s]+", raw_skill)

            matched = False

            for token in tokens:

                token = token.strip()

                if token in self.skill_aliases:
                    normalized.add(self.skill_aliases[token])
                    matched = True

            # Preserve unknown custom skills rather than discarding them.
            if not matched:
                normalized.add(raw_skill.strip().title())

        return sorted(normalized)

    # ==================================
    # ANALYZE LEARNER SKILLS
    # ==================================

    def analyze(
        self,
        discovery_results,
        claimed_skills=None,
        assessment_scores=None
    ):

        claimed_skills = self.normalize_claimed_skills(
            claimed_skills or []
        )

        assessment_scores = assessment_scores or {}

        skill_map = {}

        # ==================================
        # 1. EXPLICIT PROJECT SKILLS
        # ==================================

        for item in discovery_results.get("explicit_skills", []):

            skill = item["skill"]

            skill_map[skill] = {
                "skill": skill,
                "project_evidence": True,
                "claimed": skill in claimed_skills,
                "semantic_candidate": False
            }

        # ==================================
        # 2. SEMANTIC CANDIDATES
        # ==================================

        for item in discovery_results.get("semantic_candidates", []):

            skill = item["skill"]

            if skill not in skill_map:

                skill_map[skill] = {
                    "skill": skill,
                    "project_evidence": False,
                    "claimed": skill in claimed_skills,
                    "semantic_candidate": True,
                    "semantic_similarity": item["confidence"]
                }

            else:

                skill_map[skill]["semantic_candidate"] = True
                skill_map[skill]["semantic_similarity"] = item["confidence"]

        # ==================================
        # 3. CLAIMED SKILLS
        # ==================================

        for skill in claimed_skills:

            if skill not in skill_map:

                skill_map[skill] = {
                    "skill": skill,
                    "project_evidence": False,
                    "claimed": True,
                    "semantic_candidate": False
                }

            else:

                skill_map[skill]["claimed"] = True

        # ==================================
        # 4. COMPETENCY EVALUATION
        # ==================================

        results = []

        for skill, evidence in skill_map.items():

            assessment_score = assessment_scores.get(skill)

            evaluation = self.competency_model.evaluate(
                skill=skill,
                assessment_score=assessment_score,
                project_evidence=evidence["project_evidence"],
                claimed=evidence["claimed"]
            )

            results.append({
                **evidence,
                **evaluation
            })

        # ==================================
        # 5. SUMMARY
        # ==================================

        return {
            "skills": results,
            "total_skills": len(results),

            "project_supported": sum(
                item["project_evidence"]
                for item in results
            ),

            "claimed_skills": sum(
                item["claimed"]
                for item in results
            ),

            "verified_skills": sum(
                item["verification_status"] == "Assessment Evaluated"
                for item in results
            ),

            "requires_assessment": sum(
                item["requires_assessment"]
                for item in results
            )
        }