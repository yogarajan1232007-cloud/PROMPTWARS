from intelligence.career_matcher import CareerMatcher


def test_career_matching():

    matcher = CareerMatcher()

    learner_skills = [

        {
            "skill": "HTML",
            "project_evidence": True,
            "claimed": True,
            "semantic_candidate": False,
            "assessment_score": None
        },

        {
            "skill": "CSS",
            "project_evidence": True,
            "claimed": True,
            "semantic_candidate": False,
            "assessment_score": None
        },

        {
            "skill": "JavaScript",
            "project_evidence": False,
            "claimed": True,
            "semantic_candidate": False,
            "assessment_score": 85
        }

    ]

    results = matcher.match_careers(
        learner_skills
    )

    assert len(results) == 3

    assert results[0]["career"] == "Full Stack Developer"

    assert results[0]["compatibility"] > 0

    assert "React" in results[0]["missing_skills"]


def test_missing_skills():

    matcher = CareerMatcher()

    results = matcher.match_careers([])

    for career in results:

        assert career["compatibility"] == 0

        assert len(career["missing_skills"]) > 0


def test_target_career():

    matcher = CareerMatcher()

    result = matcher.analyze_career(
        "AI Engineer",
        []
    )

    assert result["career"] == "AI Engineer"

    assert result["compatibility"] == 0