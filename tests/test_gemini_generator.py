import pytest

from rag.generator import GeminiGenerator


class FakeResponse:

    text = "## Explanation\nCSS is used to style web pages."


class FakeModels:

    def generate_content(self, **kwargs):

        assert kwargs["contents"]

        return FakeResponse()


class FakeClient:

    def __init__(self):

        self.models = FakeModels()


def test_gemini_generation():

    generator = GeminiGenerator(
        client=FakeClient()
    )

    documents = [
        {
            "source": "fullstack_learning.txt",
            "text": "CSS is used to style HTML elements."
        }
    ]

    response = generator.generate(
        question="Explain CSS",
        retrieved_documents=documents,
        learner_context={
            "skill": "CSS",
            "experience_level": "Beginner"
        }
    )

    assert "CSS" in response


def test_empty_question():

    generator = GeminiGenerator(
        client=FakeClient()
    )

    with pytest.raises(ValueError):

        generator.generate(
            question="",
            retrieved_documents=[
                {
                    "source": "test.txt",
                    "text": "Sample content"
                }
            ]
        )


def test_missing_documents():

    generator = GeminiGenerator(
        client=FakeClient()
    )

    with pytest.raises(ValueError):

        generator.generate(
            question="Explain React",
            retrieved_documents=[]
        )