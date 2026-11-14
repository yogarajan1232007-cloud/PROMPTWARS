from unittest.mock import patch

from agents.performance_agent import PerformanceAgent


def test_performance_agent_initialization():

    agent = PerformanceAgent()

    assert agent.feature_extractor is not None


def test_performance_agent_missing_learner():

    with patch(
        "agents.performance_agent.SessionLocal"
    ) as mock_session:

        db = mock_session.return_value

        db.query.return_value.filter.return_value.first.return_value = None

        agent = PerformanceAgent()

        try:
            agent.analyze_learner(999)

            assert False, "Expected ValueError"

        except ValueError as error:

            assert "Learner not found" in str(error)

        finally:

            db.close()