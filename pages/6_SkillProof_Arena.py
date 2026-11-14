import streamlit as st
import json

from database.db import SessionLocal
from database.models import Learner, Assessment
from agents.assessment_agent import AssessmentAgent


st.set_page_config(
    page_title="SkillProof Arena",
    page_icon="🎯",
    layout="wide"
)


@st.cache_resource
def load_assessment_agent():
    return AssessmentAgent()


agent = load_assessment_agent()


def get_learners():

    db = SessionLocal()

    try:
        return db.query(Learner).order_by(Learner.name).all()
    finally:
        db.close()


def get_assessment_history(learner_id):

    db = SessionLocal()

    try:
        return (
            db.query(Assessment)
            .filter(Assessment.learner_id == learner_id)
            .order_by(Assessment.completed_at.desc())
            .limit(10)
            .all()
        )
    finally:
        db.close()


st.title("🎯 SkillProof Arena")

st.write(
    "Evaluate your technical knowledge through skill-based assessments. "
    "Track your performance and identify areas for improvement."
)

st.divider()

learners = get_learners()

if not learners:

    st.warning("No learners found. Please create a learner profile first.")
    st.stop()


learner_options = {
    f"{learner.name} ({learner.email})": learner.id
    for learner in learners
}

selected_learner = st.selectbox(
    "Select Learner",
    list(learner_options.keys())
)

learner_id = learner_options[selected_learner]

st.divider()

st.subheader("Start New Assessment")

col1, col2 = st.columns(2)

with col1:

    available_skills = agent.get_available_skills()

    selected_skill = st.selectbox(
        "Select Skill",
        available_skills
    )

with col2:

    difficulty = st.selectbox(
        "Select Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )


if "assessment_attempt" not in st.session_state:
    st.session_state.assessment_attempt = None


if st.button("Start Assessment", type="primary"):

    questions = agent.get_questions(
        skill=selected_skill,
        difficulty=difficulty,
        count=5
    )

    st.session_state.assessment_attempt = {
        "learner_id": learner_id,
        "skill": selected_skill,
        "difficulty": difficulty,
        "questions": questions
    }

    st.rerun()


attempt = st.session_state.assessment_attempt


if attempt:

    if attempt["learner_id"] != learner_id:
        st.session_state.assessment_attempt = None
        st.rerun()

    st.divider()

    st.subheader(
        f"{attempt['skill']} — {attempt['difficulty']} Assessment"
    )

    st.info(
        f"Total Questions: {len(attempt['questions'])} | "
        "Each question carries equal marks."
    )

    with st.form("assessment_form"):

        answers = []

        for index, question in enumerate(attempt["questions"]):

            st.markdown(
                f"**Question {index + 1}. {question['question']}**"
            )

            selected_option = st.radio(
                "Choose your answer:",
                options=range(len(question["options"])),
                format_func=lambda x, opts=question["options"]: opts[x],
                key=f"assessment_question_{index}",
                index=None
            )

            answers.append(selected_option)

            st.divider()

        submitted = st.form_submit_button(
            "Submit Assessment",
            type="primary"
        )

        if submitted:

            if any(answer is None for answer in answers):

                st.error("Please answer all questions before submitting.")

            else:

                try:

                    result = agent.evaluate_answers(
                        skill=attempt["skill"],
                        difficulty=attempt["difficulty"],
                        questions=attempt["questions"],
                        answers=answers
                    )

                    assessment_id = agent.save_result(
                        learner_id=attempt["learner_id"],
                        result=result
                    )

                    st.session_state.last_assessment_result = result
                    st.session_state.last_assessment_id = assessment_id
                    st.session_state.assessment_attempt = None

                    st.rerun()

                except (ValueError, RuntimeError) as error:

                    st.error(f"Assessment could not be saved: {error}")


if "last_assessment_result" in st.session_state:

    result = st.session_state.last_assessment_result

    st.divider()
    st.subheader("Assessment Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Score", f"{result['score']}%")
    col2.metric(
        "Correct Answers",
        f"{result['correct_answers']}/{result['total_questions']}"
    )
    col3.metric("Difficulty", result["difficulty"])

    if result["score"] >= 80:

        st.success("Excellent performance! Keep progressing.")

    elif result["score"] >= 50:

        st.info("Good effort. Continue practising this skill.")

    else:

        st.warning("You need more practice in this skill.")

    st.subheader("Question-wise Feedback")

    for index, item in enumerate(result["feedback"]):

        if item["correct"]:

            st.success(f"Question {index + 1}: Correct")

        else:

            st.error(f"Question {index + 1}: Incorrect")

        st.write(item["question"])
        st.write("Explanation:", item["explanation"])

    if st.button("Clear Result"):

      del st.session_state.last_assessment_result
      st.session_state.pop("last_assessment_id", None)
      st.rerun()