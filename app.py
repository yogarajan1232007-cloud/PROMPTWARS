import streamlit as st
from database.db import init_db

st.set_page_config(
    page_title="SKILLMIND AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_db()

# Custom styling
st.markdown("""
<style>

.stApp {
    background-color: #0B1020;
    color: #F8FAFC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F8FAFC;
}

[data-testid="stMetric"] {
    background: #151D32;
    border: 1px solid #273450;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stSidebar"] {
    background-color: #10182A;
}

.stButton button {
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    st.title("🧠 SKILLMIND AI")

    st.caption("Career Intelligence Platform")

    st.divider()

    st.markdown("### INTELLIGENCE ENGINES")

    st.markdown("""
    🔍 Discovery Intelligence

    🧬 Competency Intelligence

    🕸️ Dependency Intelligence

    🤖 Adaptive Intelligence
    """)

    st.divider()

    st.caption("Agentic AI • Deep Learning • RAG")


# Main page
st.title("Welcome to SKILLMIND AI")

st.markdown(
    "### Autonomous Career Intelligence & Competency Evolution"
)

st.write(
    "Discover your hidden capabilities, validate your "
    "competencies and engineer your personalized career pathway."
)

st.divider()

# Metrics
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("AI Agents", "8")

with c2:
    st.metric("Intelligence Engines", "4")

with c3:
    st.metric("Learning System", "Adaptive")

with c4:
    st.metric("Platform Status", "Online")

st.divider()

# Introduction
st.subheader("Your Career Intelligence Journey")

col1, col2 = st.columns(2)

with col1:

    st.info("""
    **01 — DISCOVER**

    AI discovers hidden skills from your projects,
    experience and existing knowledge.
    """)

    st.info("""
    **02 — VALIDATE**

    Compare claimed skills with demonstrated
    competencies using SkillProof.
    """)

with col2:

    st.info("""
    **03 — DEVELOP**

    Generate dependency-aware learning roadmaps
    using AI agents and RAG.
    """)

    st.info("""
    **04 — EVOLVE**

    Continuously adapt your learning strategy
    based on assessment performance.
    """)

st.divider()

st.success(
    "Getting started: Create your learner profile "
    "using the Learner Profile page in the sidebar."
)