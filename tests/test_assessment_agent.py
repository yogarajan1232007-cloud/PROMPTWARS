from agents.assessment_agent import AssessmentAgent


def test_available_skills():

    agent = AssessmentAgent()

    skills = agent.get_available_skills()

    assert "React" in skills


def test_get_questions():

    agent = AssessmentAgent()

    questions = agent.get_questions(
        skill="React",
        difficulty="Beginner",
        count=2
    )

    assert len(questions) == 2

    assert "question" in questions[0]
    assert "options" in questions[0]

    assert "answer" not in questions[0]


def test_evaluate_answers():

    agent = AssessmentAgent()

    questions = agent.get_questions(
        skill="React",
        difficulty="Beginner",
        count=3
    )

    answers = [
        agent.question_bank["React"]["Beginner"][q["id"]]["answer"]
        for q in questions
    ]

    result = agent.evaluate_answers(
        skill="React",
        difficulty="Beginner",
        questions=questions,
        answers=answers
    )

    assert result["score"] == 100
    assert result["correct_answers"] == 3


def test_invalid_skill():

    agent = AssessmentAgent()

    try:

        agent.get_questions(
            skill="Unknown",
            difficulty="Beginner"
        )

        assert False

    except ValueError:
        assert True