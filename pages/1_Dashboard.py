import streamlit as st

from database.db import SessionLocal
from database.models import Learner, LearnerSkill, Project

st.set_page_config(
    page_title="Dashboard | SKILLMIND",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Career Intelligence Dashboard")

session = SessionLocal()

try:

    learners = session.query(Learner).count()
    skills = session.query(LearnerSkill).count()
    projects = session.query(Project).count()

    c1, c2, c3 = st.columns(3)

    c1.metric("Registered Learners", learners)
    c2.metric("Skills Identified", skills)
    c3.metric("Projects Analysed", projects)

    st.divider()

    st.subheader("Platform Intelligence")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### AI Agent Network")

        agents = [
            "Discovery Agent",
            "Competency Agent",
            "Dependency Agent",
            "Career Agent",
            "Learning Agent",
            "Assessment Agent",
            "Retention Agent",
            "Mentor Agent"
        ]

        for agent in agents:
            st.write(f"🟢 {agent}")

    with col2:

        st.markdown("### Intelligence Capabilities")

        capabilities = [
            "Hidden Skill Discovery",
            "Competency Validation",
            "Skill Dependency Mapping",
            "Career Matching",
            "RAG Resource Retrieval",
            "Adaptive Learning"
        ]

        for capability in capabilities:
            st.write(f"🔹 {capability}")

    st.divider()

    st.subheader("Registered Learners")

    records = session.query(Learner).all()

    if records:

        for learner in records:

            st.write(
                f"**{learner.name}** — "
                f"{learner.target_career}"
            )

    else:

        st.info("No learners registered yet.")

finally:

    session.close()