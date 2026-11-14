from intelligence.skill_analyzer import SkillAnalyzer


def test_skill_analysis():

    analyzer = SkillAnalyzer()

    discovery_results = {

        "explicit_skills": [
            {
                "skill": "Python",
                "evidence_type": "Explicit Evidence"
            }
        ],

        "semantic_candidates": [
            {
                "skill": "Machine Learning",
                "confidence": 0.78
            }
        ]

    }

    result = analyzer.analyze(

        discovery_results,

        claimed_skills=["Python", "SQL"],

        assessment_scores={
            "Python": 85
        }

    )

    assert result["total_skills"] == 3

    assert result["verified_skills"] == 1

    assert result["requires_assessment"] == 2


def test_unverified_skill():

    analyzer = SkillAnalyzer()

    result = analyzer.competency_model.evaluate(

        skill="React",

        claimed=True

    )

    assert result["verification_status"] == "Self Claimed"

    assert result["requires_assessment"] is True