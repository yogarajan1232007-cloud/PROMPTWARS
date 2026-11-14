from intelligence.adaptive_engine import AdaptiveLearningEngine


def test_remedial_learning():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy(33)

    assert result["strategy"] == "remedial_learning"


def test_focused_practice():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy(50)

    assert result["strategy"] == "focused_practice"


def test_reinforcement():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy(70)

    assert result["strategy"] == "reinforcement"


def test_advanced_learning():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy(85)

    assert result["strategy"] == "advanced_learning"


def test_mastery_challenge():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy(95)

    assert result["strategy"] == "mastery_challenge"


def test_assessment_required():
    engine = AdaptiveLearningEngine()
    result = engine.determine_strategy()

    assert result["strategy"] == "assessment_required"