import streamlit as st
import pandas as pd
import plotly.express as px

from database.db import SessionLocal
from database.models import Learner

from agents.performance_agent import PerformanceAgent


st.set_page_config(
    page_title="Progress Analytics",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# LOAD PERFORMANCE AGENT
# =====================================================

@st.cache_resource
def load_performance_agent():
    return PerformanceAgent()


performance_agent = load_performance_agent()


# =====================================================
# DATABASE FUNCTIONS
# =====================================================

def get_learners():

    db = SessionLocal()

    try:

        learners = db.query(Learner).order_by(
            Learner.name
        ).all()

        return [
            {
                "id": learner.id,
                "name": learner.name,
                "email": learner.email
            }
            for learner in learners
        ]

    finally:
        db.close()


# =====================================================
# PAGE HEADER
# =====================================================

st.title("📊 Progress Analytics")

st.write(
    "Understand your learning performance, "
    "track skill development and identify areas "
    "that need improvement."
)

st.divider()


# =====================================================
# LEARNER SELECTION
# =====================================================

learners = get_learners()

if not learners:

    st.warning(
        "No learner profiles found. "
        "Please create a learner profile first."
    )

    st.stop()


learner_options = {
    f"{learner['name']} ({learner['email']})": learner["id"]
    for learner in learners
}


selected_learner = st.selectbox(
    "Select Learner",
    list(learner_options.keys())
)


learner_id = learner_options[selected_learner]


# =====================================================
# PERFORMANCE ANALYSIS
# =====================================================

try:

    analysis = performance_agent.analyze_learner(
        learner_id
    )

except Exception as error:

    st.error(f"Performance analysis failed: {error}")
    st.stop()


total_assessments = analysis["total_assessments"]

if total_assessments == 0:

    st.info(
        "No assessment records available yet. "
        "Complete an assessment in SkillProof Arena "
        "to unlock your analytics."
    )

    st.stop()


history = pd.DataFrame(analysis["history"])

skill_insights = analysis["skill_insights"]


if history.empty:

    st.info("No performance history available.")
    st.stop()


history["completed_at"] = pd.to_datetime(
    history["completed_at"]
)


# =====================================================
# OVERALL PERFORMANCE
# =====================================================

st.subheader("Overall Performance")

average_score = round(
    history["score"].mean(),
    2
)

latest_score = history.iloc[-1]["score"]

total_skills = history["skill"].nunique()

if len(history) >= 2:

    previous_score = history.iloc[-2]["score"]

    score_change = round(
        latest_score - previous_score,
        2
    )

else:

    score_change = 0


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Score",
    f"{average_score}%"
)

col2.metric(
    "Latest Score",
    f"{latest_score}%"
)

col3.metric(
    "Total Assessments",
    total_assessments
)

col4.metric(
    "Skills Assessed",
    total_skills
)


st.divider()


# =====================================================
# SKILL PERFORMANCE
# =====================================================

st.subheader("Skill-wise Performance")

skill_df = pd.DataFrame(skill_insights)

if not skill_df.empty:

    fig = px.bar(
        skill_df,
        x="skill",
        y="average_score",
        color="average_score",
        range_y=[0, 100],
        text="average_score",
        title="Average Performance by Skill",
        labels={
            "skill": "Skill",
            "average_score": "Average Score (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text}%",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Average Score (%)",
        xaxis_title="Skill"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


st.divider()


# =====================================================
# LEARNING PERFORMANCE TREND
# =====================================================

st.subheader("Learning Performance Trend")

history = history.sort_values("completed_at")

fig = px.line(
    history,
    x="completed_at",
    y="score",
    color="skill",
    markers=True,
    range_y=[0, 100],
    title="Assessment Score Progression",
    labels={
        "completed_at": "Assessment Date",
        "score": "Score (%)",
        "skill": "Skill"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


st.divider()


# =====================================================
# STRONGEST AND WEAKEST SKILLS
# =====================================================

st.subheader("Skill Intelligence")

col1, col2 = st.columns(2)

if not skill_df.empty:

    strongest = skill_df.sort_values(
        "average_score",
        ascending=False
    ).iloc[0]

    weakest = skill_df.sort_values(
        "latest_score",
        ascending=True
    ).iloc[0]

    with col1:

        st.success("Strongest Skill")

        st.metric(
            strongest["skill"],
            f"{strongest['average_score']}%"
        )

    with col2:

        st.warning("Skill Requiring Attention")

        st.metric(
            weakest["skill"],
            f"{weakest['latest_score']}%"
        )


st.divider()


# =====================================================
# PERFORMANCE AGENT INSIGHTS
# =====================================================

st.subheader("Performance Agent Recommendations")

for insight in skill_insights:

    with st.expander(
        f"{insight['skill']} — {insight['trend']}"
    ):

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Score",
            f"{insight['average_score']}%"
        )

        col2.metric(
            "Latest Score",
            f"{insight['latest_score']}%"
        )

        col3.metric(
            "Improvement",
            f"{insight['improvement']:+.2f}%"
        )

        st.write(
            f"Assessment Attempts: "
            f"{insight['assessment_count']}"
        )

        st.write(
            f"Performance Trend: {insight['trend']}"
        )

        st.info(
            f"Recommendation: {insight['recommendation']}"
        )


st.divider()


# =====================================================
# ASSESSMENT HISTORY
# =====================================================

st.subheader("Assessment History")

display_history = history.sort_values(
    "completed_at",
    ascending=False
)

st.dataframe(
    display_history[
        [
            "skill",
            "score",
            "difficulty",
            "attempt_number",
            "completed_at"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


st.caption(
    "Performance insights are calculated from recorded "
    "assessment attempts. They are not predictions of "
    "future academic or professional performance."
)