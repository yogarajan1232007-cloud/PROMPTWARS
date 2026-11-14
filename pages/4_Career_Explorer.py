import streamlit as st
import pandas as pd

from database.db import init_db, SessionLocal
from database.models import Learner

from agents.discovery_agent import DiscoveryAgent
from agents.career_agent import CareerAgent
from intelligence.skill_analyzer import SkillAnalyzer


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Career Explorer | SkillMind AI",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Career Explorer")
st.caption(
    "Discover career opportunities using your skills, "
    "project evidence and assessment results."
)

init_db()


# =====================================================
# CACHED AI COMPONENTS
# =====================================================

@st.cache_resource
def get_discovery_agent():
    return DiscoveryAgent()


@st.cache_resource
def get_skill_analyzer():
    return SkillAnalyzer()


@st.cache_resource
def get_career_agent():
    return CareerAgent()


discovery_agent = get_discovery_agent()
skill_analyzer = get_skill_analyzer()
career_agent = get_career_agent()


# =====================================================
# LEARNER SELECTION
# =====================================================

db = SessionLocal()

try:

    learners = db.query(Learner).order_by(Learner.id).all()

    if not learners:

        st.warning(
            "No learner profiles found. "
            "Create a profile in Learner Profile first."
        )

    else:

        learner_options = {
            f"{learner.name} ({learner.email})": learner.id
            for learner in learners
        }

        selected_name = st.selectbox(
            "Select Learner",
            list(learner_options.keys())
        )

        learner_id = learner_options[selected_name]

        learner = db.query(Learner).filter(
            Learner.id == learner_id
        ).first()

        st.divider()

        # =====================================================
        # LEARNER OVERVIEW
        # =====================================================

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Projects", len(learner.projects))

        with col2:
            st.metric("Claimed Skills", len(learner.skills))

        with col3:
            st.metric(
                "Target Career",
                learner.target_career or "Not selected"
            )

        # =====================================================
        # ANALYSIS BUTTON
        # =====================================================

        if st.button(
            "🚀 Analyze My Career Opportunities",
            type="primary",
            use_container_width=True
        ):

            with st.spinner(
                "Analyzing your projects, skills and career opportunities..."
            ):

                # ---------------------------------------------
                # 1. COLLECT CLAIMED SKILLS
                # ---------------------------------------------

                claimed_skills = [
                    skill.skill_name
                    for skill in learner.skills
                ]

                # ---------------------------------------------
                # 2. COLLECT ASSESSMENT SCORES
                # ---------------------------------------------

                assessment_scores = {}

                sorted_assessments = sorted(
                    learner.assessments,
                    key=lambda item: item.completed_at,
                    reverse=True
                )

                for assessment in sorted_assessments:

                    skill_name = assessment.skill_name

                    if skill_name not in assessment_scores:

                        total = assessment.total_marks or 100

                        score = (
                            assessment.score / total * 100
                            if total > 0 else 0
                        )

                        assessment_scores[skill_name] = round(
                            score, 2
                        )

                # ---------------------------------------------
                # 3. DISCOVER SKILLS FROM PROJECTS
                # ---------------------------------------------

                explicit_map = {}
                semantic_map = {}

                for project in learner.projects:

                    project_text = " ".join([
                        project.project_name or "",
                        project.description or "",
                        project.technologies or ""
                    ])

                    if not project_text.strip():
                        continue

                    discovery = discovery_agent.discover(
                        project_text
                    )

                    for item in discovery["explicit_skills"]:

                        skill = item["skill"]

                        if skill not in explicit_map:
                            explicit_map[skill] = item

                    for item in discovery["semantic_candidates"]:

                        skill = item["skill"]

                        if (
                            skill not in semantic_map
                            or item["confidence"]
                            > semantic_map[skill]["confidence"]
                        ):
                            semantic_map[skill] = item

                # ---------------------------------------------
                # 4. COMBINE DISCOVERY RESULTS
                # ---------------------------------------------

                discovery_results = {
                    "explicit_skills": list(
                        explicit_map.values()
                    ),
                    "semantic_candidates": [
                        item
                        for skill, item in semantic_map.items()
                        if skill not in explicit_map
                    ]
                }

                # ---------------------------------------------
                # 5. ANALYZE COMPETENCIES
                # ---------------------------------------------

                skill_analysis = skill_analyzer.analyze(
                    discovery_results=discovery_results,
                    claimed_skills=claimed_skills,
                    assessment_scores=assessment_scores
                )

                # ---------------------------------------------
                # 6. CAREER MATCHING
                # ---------------------------------------------

                career_analysis = career_agent.analyze(
                    learner_skills=skill_analysis["skills"],
                    target_career=learner.target_career
                )

                # ---------------------------------------------
                # 7. SAVE RESULTS IN SESSION
                # ---------------------------------------------

                st.session_state[
                    f"career_analysis_{learner_id}"
                ] = {
                    "skills": skill_analysis,
                    "careers": career_analysis
                }

            st.success("Career analysis completed successfully!")

        # =====================================================
        # DISPLAY RESULTS
        # =====================================================

        result_key = f"career_analysis_{learner_id}"

        if result_key in st.session_state:

            results = st.session_state[result_key]

            skill_analysis = results["skills"]
            career_analysis = results["careers"]

            st.divider()

            # ---------------------------------------------
            # SKILL SUMMARY
            # ---------------------------------------------

            st.header("📊 Your Skill Intelligence")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Skills",
                skill_analysis["total_skills"]
            )

            col2.metric(
                "Project Supported",
                skill_analysis["project_supported"]
            )

            col3.metric(
                "Assessment Evaluated",
                skill_analysis["verified_skills"]
            )

            col4.metric(
                "Need Assessment",
                skill_analysis["requires_assessment"]
            )

            # ---------------------------------------------
            # CAREER RANKINGS
            # ---------------------------------------------

            st.header("🏆 Career Compatibility Rankings")

            rankings = career_analysis["career_rankings"]

            if rankings:

                ranking_data = []

                for item in rankings:

                    ranking_data.append({
                        "Career": item["career"],
                        "Compatibility": item["compatibility"],
                        "Skill Coverage": item["skill_coverage"]
                    })

                ranking_df = pd.DataFrame(ranking_data)

                st.bar_chart(
                    ranking_df.set_index("Career")[
                        "Compatibility"
                    ]
                )

                st.dataframe(
                    ranking_df,
                    use_container_width=True,
                    hide_index=True
                )

                # ---------------------------------------------
                # TARGET CAREER COMPARISON
                # ---------------------------------------------

                target = career_analysis["target_career"]

                if target:

                    st.subheader(
                        f"🎯 Your Target: {target['career']}"
                    )

                    st.metric(
                        "Compatibility Score",
                        f"{target['compatibility']}%"
                    )

                    st.progress(
                        min(
                            max(
                                target["compatibility"] / 100,
                                0
                            ),
                            1
                        )
                    )

                    st.caption(
                        "This is an evidence-weighted heuristic score, "
                        "not a probability of getting hired."
                    )

                    # -----------------------------------------
                    # SKILL BREAKDOWN
                    # -----------------------------------------

                    col1, col2 = st.columns(2)

                    with col1:

                        st.subheader("✅ Assessment Evaluated")

                        if target["verified_skills"]:
                            for skill in target["verified_skills"]:
                                st.write(f"• {skill}")
                        else:
                            st.info("No assessment-evaluated skills yet.")

                        st.subheader("🟡 Partial Evidence")

                        if target["partial_skills"]:
                            for skill in target["partial_skills"]:
                                st.write(f"• {skill}")
                        else:
                            st.info("No partial evidence.")

                    with col2:

                        st.subheader("🔴 Skills to Develop")

                        if target["missing_skills"]:
                            for skill in target["missing_skills"]:
                                st.write(f"• {skill}")
                        else:
                            st.success(
                                "No missing skills in this career dataset!"
                            )

                else:

                    st.info(
                        "Your current target career is not included "
                        "in the available career dataset. "
                        "You can explore the rankings above."
                    )

                # ---------------------------------------------
                # CAREER COMPARISON SELECTOR
                # ---------------------------------------------

                st.divider()

                st.header("🔍 Explore Individual Careers")

                selected_career = st.selectbox(
                    "Choose a career",
                    [item["career"] for item in rankings]
                )

                selected_result = next(
                    item for item in rankings
                    if item["career"] == selected_career
                )

                st.subheader(selected_career)

                st.write(
                    f"Compatibility: "
                    f"{selected_result['compatibility']}%"
                )

                st.write(
                    f"Skill coverage: "
                    f"{selected_result['skill_coverage']}%"
                )

                st.write("**Missing skills:**")

                if selected_result["missing_skills"]:
                    st.write(
                        ", ".join(selected_result["missing_skills"])
                    )
                else:
                    st.success("All listed skills have some evidence.")

            else:

                st.warning("No career matches were generated.")

finally:

    db.close()