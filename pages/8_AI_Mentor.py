import streamlit as st

from database.db import SessionLocal
from database.models import Learner

from agents.orchestrator import SkillMindOrchestrator


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Mentor | SkillMind AI",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    color: #9CA3AF;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background: linear-gradient(135deg, #172554, #1e293b);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #334155;
    margin-bottom: 12px;
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
}

.metric-value {
    font-size: 27px;
    font-weight: 800;
    color: #ffffff;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

.success-box {
    background: #064e3b;
    padding: 15px;
    border-radius: 10px;
    color: #d1fae5;
}

.warning-box {
    background: #78350f;
    padding: 15px;
    border-radius: 10px;
    color: #fef3c7;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# CACHED ORCHESTRATOR
# ============================================================

@st.cache_resource
def get_orchestrator():

    return SkillMindOrchestrator()


# ============================================================
# DATABASE FUNCTIONS
# ============================================================

def get_learners():

    db = SessionLocal()

    try:

        learners = db.query(Learner).order_by(
            Learner.id
        ).all()

        return [
            {
                "id": learner.id,
                "name": learner.name,
                "email": learner.email,
                "career": learner.target_career
            }
            for learner in learners
        ]

    finally:

        db.close()


# ============================================================
# SESSION INITIALIZATION
# ============================================================

if "mentor_state" not in st.session_state:
    st.session_state.mentor_state = None

if "mentor_learner_id" not in st.session_state:
    st.session_state.mentor_learner_id = None

if "mentor_chat" not in st.session_state:
    st.session_state.mentor_chat = []


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🤖 SKILLMIND AI MENTOR</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent AI career mentor powered by Gemini, '
    'RAG and multi-agent intelligence.'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# LEARNER SELECTION
# ============================================================

learners = get_learners()

if not learners:

    st.warning(
        "No learner profiles found. Please create a learner "
        "profile before using the AI Mentor."
    )

    st.stop()


learner_options = {
    f"{learner['name']} | {learner['email']}": learner["id"]
    for learner in learners
}

selected_learner_label = st.selectbox(
    "Select Learner",
    options=list(learner_options.keys())
)

selected_learner_id = learner_options[
    selected_learner_label
]


# Reset learner-specific state when selection changes

if st.session_state.mentor_learner_id != selected_learner_id:

    st.session_state.mentor_learner_id = selected_learner_id

    st.session_state.mentor_state = None

    st.session_state.mentor_chat = []


# ============================================================
# GET ORCHESTRATOR
# ============================================================

orchestrator = get_orchestrator()


# ============================================================
# GENERATE PERSONALIZED REPORT
# ============================================================

st.markdown(
    '<div class="section-title">🧠 Personalized AI Analysis</div>',
    unsafe_allow_html=True
)

st.write(
    "Analyze your skills, assessment performance, career goals "
    "and adaptive learning recommendations."
)

if st.button(
    "✨ Generate My AI Mentor Report",
    type="primary",
    use_container_width=True
):

    with st.spinner(
        "SkillMind AI is analyzing your learning profile..."
    ):

        try:

            result = orchestrator.run(
                learner_id=selected_learner_id,
                generate_learning_content=False
            )

            st.session_state.mentor_state = result

            st.session_state.mentor_chat = []

            st.success(
                "Your personalized AI Mentor report is ready!"
            )

        except Exception as error:

            st.error(
                f"Unable to generate AI report: {error}"
            )


# ============================================================
# CHECK REPORT AVAILABILITY
# ============================================================

mentor_state = st.session_state.mentor_state

if not mentor_state:

    st.info(
        "Click 'Generate My AI Mentor Report' to begin "
        "your personalized AI learning analysis."
    )

    st.stop()


# ============================================================
# EXTRACT AGENT RESULTS
# ============================================================

profile = mentor_state.get(
    "learner_profile", {}
)

competency = mentor_state.get(
    "competency_analysis", {}
)

career = mentor_state.get(
    "career_analysis", {}
)

performance = mentor_state.get(
    "performance_analysis", {}
)

learning_path = mentor_state.get(
    "learning_path", {}
)

adaptive = mentor_state.get(
    "adaptive_analysis", {}
)

mentor = mentor_state.get(
    "mentor_guidance", {}
)


# ============================================================
# LEARNER OVERVIEW
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">👤 Learner Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Learner",
        profile.get("name", "Learner")
    )

with col2:

    st.metric(
        "Target Career",
        profile.get("target_career", "Not set")
    )

with col3:

    st.metric(
        "Experience",
        profile.get("experience_level", "Beginner")
    )

with col4:

    st.metric(
        "Total Skills",
        competency.get("total_skills", 0)
    )


# ============================================================
# CAREER READINESS
# ============================================================

st.markdown(
    '<div class="section-title">🎯 Career Readiness</div>',
    unsafe_allow_html=True
)

target_analysis = career.get("target_career") or {}

career_col1, career_col2, career_col3 = st.columns(3)

with career_col1:

    st.metric(
        "Career Compatibility",
        f"{target_analysis.get('compatibility', 0)}%"
    )

with career_col2:

    st.metric(
        "Skill Coverage",
        f"{target_analysis.get('skill_coverage', 0)}%"
    )

with career_col3:

    st.metric(
        "Missing Skills",
        len(learning_path.get("missing_skills", []))
    )

st.caption(
    "Career compatibility is a heuristic estimate based on "
    "available skill evidence, not a hiring probability."
)


# ============================================================
# PERFORMANCE ANALYSIS
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">📊 Assessment Performance</div>',
    unsafe_allow_html=True
)

skill_insights = performance.get(
    "skill_insights", []
)

if skill_insights:

    for item in skill_insights:

        skill = item.get("skill", "Unknown")

        score = item.get("latest_score", 0)

        with st.container(border=True):

            col1, col2, col3 = st.columns([2, 2, 2])

            with col1:

                st.write(f"**{skill}**")

            with col2:

                st.progress(
                    max(0.0, min(float(score) / 100, 1.0))
                )

                st.caption(f"Score: {score:.2f}%")

            with col3:

                st.write(
                    item.get("recommendation", "No recommendation")
                )

else:

    st.info(
        "No assessments completed yet. Take a SkillProof "
        "assessment to receive performance insights."
    )


# ============================================================
# ADAPTIVE LEARNING RECOMMENDATIONS
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">⚡ Adaptive Learning Strategy</div>',
    unsafe_allow_html=True
)

adaptive_recommendations = adaptive.get(
    "recommendations", []
)

if adaptive_recommendations:

    for item in adaptive_recommendations:

        skill = item.get("skill", "Unknown")

        strategy = item.get(
            "strategy", "assessment_required"
        )

        priority = item.get("priority", "Medium")

        with st.container(border=True):

            col1, col2, col3 = st.columns([2, 3, 1])

            with col1:

                st.write(f"**{skill}**")

            with col2:

                st.write(
                    strategy.replace("_", " ").title()
                )

            with col3:

                st.write(f"**{priority}**")

else:

    st.info("No adaptive recommendations available.")


# ============================================================
# LEARNING ROADMAP
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">🗺️ Recommended Learning Path</div>',
    unsafe_allow_html=True
)

recommended_order = learning_path.get(
    "recommended_order", []
)

if recommended_order:

    for index, skill in enumerate(recommended_order, start=1):

        st.write(f"**{index}.** {skill}")

else:

    st.success(
        "No missing skills in the current dependency roadmap."
    )


# ============================================================
# GEMINI AI MENTOR REPORT
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">✨ Gemini AI Mentor Report</div>',
    unsafe_allow_html=True
)

if mentor.get("success"):

    st.markdown(
        mentor.get("guidance", "No guidance available.")
    )

    sources = mentor.get("sources", [])

    if sources:

        with st.expander("📚 Retrieved Knowledge Sources"):

            for source in sources:

                st.write(f"- {source}")

else:

    st.error(
        "AI Mentor report generation failed: "
        + mentor.get("error", "Unknown error")
    )


# ============================================================
# CONVERSATIONAL AI MENTOR
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">💬 Chat with Your AI Mentor</div>',
    unsafe_allow_html=True
)

st.write(
    "Ask questions about your skills, career, assessments, "
    "learning roadmap and technical concepts."
)


# Display previous messages

for message in st.session_state.mentor_chat:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("Knowledge Sources"):

                for source in message["sources"]:

                    st.write(f"- {source}")


# Chat input

question = st.chat_input(
    "Ask your AI Mentor anything..."
)


if question:

    st.session_state.mentor_chat.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Your AI Mentor is thinking..."):

            response = orchestrator.mentor_agent.answer_question(
                question=question,

                learner_profile=profile,

                competency_analysis=competency,

                career_analysis=career,

                performance_analysis=performance,

                learning_path=learning_path,

                adaptive_analysis=adaptive
            )

            if response.get("success"):

                answer = response["answer"]

                sources = response.get("sources", [])

                st.markdown(answer)

                if sources:

                    with st.expander("📚 Knowledge Sources"):

                        for source in sources:

                            st.write(f"- {source}")

                st.session_state.mentor_chat.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            else:

                error_message = response.get(
                    "error", "Something went wrong."
                )

                st.error(error_message)

                st.session_state.mentor_chat.append({
                    "role": "assistant",
                    "content": f"Unable to answer: {error_message}"
                })


# ============================================================
# CLEAR CHAT
# ============================================================

if st.session_state.mentor_chat:

    if st.button("🗑️ Clear Chat History"):

        st.session_state.mentor_chat = []

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "SKILLMIND AI | Personalized Learning Intelligence | "
    "Powered by Gemini, RAG and LangGraph"
)