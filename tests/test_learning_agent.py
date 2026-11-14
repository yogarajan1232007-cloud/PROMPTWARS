from unittest.mock import MagicMock

from agents.learning_agent import LearningAgent


def test_learning_agent_teach():

    agent = LearningAgent()

    agent.retriever = MagicMock()
    agent.generator = MagicMock()

    agent.initialized = True

    agent.retriever.retrieve.return_value = [
        {
            "source": "fullstack_learning.txt",
            "text": "React is used to build user interfaces."
        }
    ]

    agent.generator.generate.return_value = (
        "React is a JavaScript library."
    )

    result = agent.teach(
        skill="React",
        question="Explain React",
        target_career="Full Stack Developer",
        experience_level="Beginner"
    )

    assert result["success"] is True
    assert result["skill"] == "React"
    assert "React" in result["answer"]
    assert "fullstack_learning.txt" in result["sources"]


def test_learning_agent_missing_knowledge():

    agent = LearningAgent()

    agent.retriever = MagicMock()
    agent.generator = MagicMock()

    agent.initialized = True

    agent.retriever.retrieve.return_value = []

    result = agent.teach(
        skill="React",
        question="Explain React"
    )

    assert result["success"] is False
    assert result["sources"] == []