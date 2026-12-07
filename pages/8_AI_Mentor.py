import streamlit as st

from database.db import SessionLocal
from database.models import Learner

from agents.mentor_agent import MentorAgent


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

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# CACHED AI MENTOR
# ============================================================

@st.cache_resource
def get_mentor_agent():

    return MentorAgent()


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
                "education": learner.education,
                "target_career": learner.target_career,
                "experience_level": learner.experience_level
            }
            for learner in learners
        ]

    finally:

        db.close()


# ============================================================
# SESSION INITIALIZATION
# ============================================================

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
    'Your intelligent AI learning and career mentor '
    'powered by Gemini and RAG.'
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
    f"{learner['name']} | {learner['email']}": learner
    for learner in learners
}

selected_learner_label = st.selectbox(
    "Select Learner",
    options=list(learner_options.keys())
)

selected_learner = learner_options[
    selected_learner_label
]

selected_learner_id = selected_learner["id"]


# ============================================================
# RESET CHAT WHEN LEARNER CHANGES
# ============================================================

if st.session_state.mentor_learner_id != selected_learner_id:

    st.session_state.mentor_learner_id = selected_learner_id

    st.session_state.mentor_chat = []


# ============================================================
# LEARNER INFORMATION
# ============================================================

with st.container(border=True):

    col1, col2, col3 = st.columns(3)

    with col1:

        st.caption("LEARNER")

        st.write(f"**{selected_learner['name']}**")

    with col2:

        st.caption("TARGET CAREER")

        st.write(
            f"**{selected_learner['target_career'] or 'Not specified'}**"
        )

    with col3:

        st.caption("EXPERIENCE LEVEL")

        st.write(
            f"**{selected_learner['experience_level'] or 'Beginner'}**"
        )


# ============================================================
# INITIALIZE AI MENTOR
# ============================================================

try:

    mentor_agent = get_mentor_agent()

except Exception as error:

    st.error(
        f"Unable to initialize AI Mentor: {error}"
    )

    st.stop()


# ============================================================
# CHATBOT HEADER
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">💬 Chat with Your AI Mentor</div>',
    unsafe_allow_html=True
)

st.write(
    "Ask questions about programming, technical concepts, "
    "career development, learning resources and skills."
)

st.info(
    "Your AI Mentor uses the SkillMind knowledge base "
    "to provide relevant learning guidance."
)


# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.mentor_chat:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("📚 Knowledge Sources"):

                for source in message["sources"]:

                    st.write(f"- {source}")


# ============================================================
# CHAT INPUT
# ============================================================

question = st.chat_input(
    "Ask your AI Mentor anything..."
)


if question:

    # Save user message

    st.session_state.mentor_chat.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("Your AI Mentor is thinking..."):

            response = mentor_agent.answer_question(

                question=question,

                learner_profile=selected_learner,

                competency_analysis={},

                career_analysis={},

                performance_analysis={},

                learning_path={},

                adaptive_analysis={}
            )

            if response.get("success"):

                answer = response.get(
                    "answer",
                    "No answer was generated."
                )

                sources = response.get("sources", [])

                st.markdown(answer)

                if sources:

                    with st.expander("📚 Knowledge Sources"):

                        for source in sources:

                            st.write(f"- {source}")

                # Save successful assistant response

                st.session_state.mentor_chat.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            else:

                error_message = response.get(
                    "error",
                    "Something went wrong."
                )

                st.warning(
                    "Your AI Mentor is temporarily unable to "
                    "answer. Please try again."
                )

                st.caption(error_message)


# ============================================================
# CLEAR CHAT
# ============================================================

if st.session_state.mentor_chat:

    st.divider()

    if st.button(
        "🗑️ Clear Chat History",
        use_container_width=True
    ):

        st.session_state.mentor_chat = []

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "SKILLMIND AI | AI Mentor | Powered by Gemini and RAG"
)