from types import SimpleNamespace

from intelligence.learner_features import LearnerFeatureExtractor


def test_extract_assessment_features():

    assessments = [
        SimpleNamespace(
            skill_name="React",
            score=40,
            total_marks=100,
            difficulty="Beginner",
            completed_at="2026-11-10"
        ),
        SimpleNamespace(
            skill_name="React",
            score=70,
            total_marks=100,
            difficulty="Intermediate",
            completed_at="2026-11-12"
        )
    ]

    extractor = LearnerFeatureExtractor()

    result = extractor.extract(assessments)

    assert len(result) == 2
    assert result.iloc[0]["score"] == 40
    assert result.iloc[1]["score"] == 70
    assert result.iloc[1]["score_change"] == 30
    assert result.iloc[1]["attempt_number"] == 2


def test_empty_assessments():

    extractor = LearnerFeatureExtractor()

    result = extractor.extract([])

    assert result.empty