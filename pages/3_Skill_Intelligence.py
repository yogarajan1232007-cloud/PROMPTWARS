import streamlit as st
import pandas as pd

from database.db import init_db, SessionLocal

from database.models import (
    Learner,
    LearnerSkill,
    Project,
    Assessment
)

from agents.discovery_agent import DiscoveryAgent

from intelligence.skill_analyzer import SkillAnalyzer


# =====================================================
# INITIALIZATION
# =====================================================

st.set_page_config(
    page_title="Skill Intelligence | SKILLMIND",
    page_icon="🧠",
    layout="wide"
)

init_db()


# =====================================================
# CACHE AI ENGINES
# =====================================================

@st.cache_resource
def load_discovery_agent():

    return DiscoveryAgent()


@st.cache_resource
def load_skill_analyzer():

    return SkillAnalyzer()


# =====================================================
# HEADER
# =====================================================

st.title("🧠 Skill Intelligence Center")

st.caption(
    "AI-powered skill discovery, evidence analysis "
    "and competency intelligence."
)

st.divider()


# =====================================================
# DATABASE CONNECTION
# =====================================================

db = SessionLocal()


try:

    learners = db.query(Learner).order_by(
        Learner.name
    ).all()

    if not learners:

        st.warning(
            "No learners found. Create a learner profile first."
        )

        st.stop()


    # =================================================
    # LEARNER SELECTION
    # =================================================

    learner_options = {
        f"{learner.name} ({learner.email})": learner.id
        for learner in learners
    }

    selected_learner = st.selectbox(
        "Select Learner",
        list(learner_options.keys())
    )

    learner_id = learner_options[selected_learner]

    learner = db.query(Learner).filter(
        Learner.id == learner_id
    ).first()


    st.divider()

    st.subheader("Learner Intelligence Profile")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Saved Projects",
        len(learner.projects)
    )

    col2.metric(
        "Claimed Skills",
        len(learner.skills)
    )

    col3.metric(
        "Assessments",
        len(learner.assessments)
    )


    # =================================================
    # PROJECT ANALYSIS
    # =================================================

    st.divider()

    st.subheader("🔍 Automatic Project Intelligence")

    st.write(
        "Analyze projects already saved in your learner profile."
    )

    if not learner.projects:

        st.warning(
            "No projects available. Add projects in Learner Profile."
        )

    else:

        for project in learner.projects:

            with st.expander(project.project_name):

                st.write(project.description)

                st.write(
                    f"**Technologies:** {project.technologies}"
                )


        analyze_button = st.button(
            "🚀 Analyze My Projects",
            width="stretch"
        )

        if analyze_button:

            with st.spinner(
                "AI agents are analyzing your project evidence..."
            ):

                discovery_agent = load_discovery_agent()

                skill_analyzer = load_skill_analyzer()


                # =====================================
                # RETRIEVE CLAIMED SKILLS
                # =====================================

                claimed_skills = [
                    skill.skill_name
                    for skill in learner.skills
                ]


                # =====================================
                # RETRIEVE ASSESSMENT RESULTS
                # =====================================

                assessment_scores = {}

                assessments = db.query(
                    Assessment
                ).filter(
                    Assessment.learner_id == learner_id
                ).order_by(
                    Assessment.completed_at.desc()
                ).all()

                for assessment in assessments:

                    if assessment.skill_name not in assessment_scores:

                        total = float(
                            assessment.total_marks or 0
                        )

                        score = float(
                            assessment.score or 0
                        )

                        if total > 0:

                            assessment_scores[
                                assessment.skill_name
                            ] = min(
                                100,
                                max(0, (score / total) * 100)
                            )


                # =====================================
                # DISCOVER SKILLS FROM ALL PROJECTS
                # =====================================

                explicit_map = {}

                candidate_map = {}

                for project in learner.projects:

                    project_text = " ".join([
                        project.project_name or "",
                        project.description or "",
                        project.technologies or ""
                    ])

                    if not project_text.strip():

                        continue

                    discovered = discovery_agent.discover(
                        project_text
                    )


                    # Explicit skills

                    for item in discovered["explicit_skills"]:

                        skill = item["skill"]

                        if skill not in explicit_map:

                            explicit_map[skill] = {
                                "skill": skill,
                                "evidence_type": "Explicit Evidence",
                                "project_sources": []
                            }

                        explicit_map[skill][
                            "project_sources"
                        ].append(project.project_name)


                    # Semantic candidates

                    for item in discovered["semantic_candidates"]:

                        skill = item["skill"]

                        if skill not in candidate_map:

                            candidate_map[skill] = {
                                "skill": skill,
                                "confidence": item["confidence"],
                                "evidence_type": "Semantic Candidate",
                                "project_sources": []
                            }

                        candidate_map[skill][
                            "project_sources"
                        ].append(project.project_name)

                        candidate_map[skill]["confidence"] = max(
                            candidate_map[skill]["confidence"],
                            item["confidence"]
                        )


                # Explicit evidence takes priority over
                # semantic suggestions.

                semantic_candidates = [

                    item

                    for skill, item in candidate_map.items()

                    if skill not in explicit_map

                ]


                discovery_results = {

                    "explicit_skills": list(
                        explicit_map.values()
                    ),

                    "semantic_candidates": semantic_candidates

                }


                # =====================================
                # COMBINE INTELLIGENCE
                # =====================================

                analysis = skill_analyzer.analyze(

                    discovery_results=discovery_results,

                    claimed_skills=claimed_skills,

                    assessment_scores=assessment_scores

                )


                # =====================================
                # ADD PROJECT SOURCE INFORMATION
                # =====================================

                for item in analysis["skills"]:

                    skill = item["skill"]

                    if skill in explicit_map:

                        item["project_sources"] = ", ".join(
                            explicit_map[skill]["project_sources"]
                        )

                    elif skill in candidate_map:

                        item["project_sources"] = ", ".join(
                            candidate_map[skill]["project_sources"]
                        )

                    else:

                        item["project_sources"] = "Learner Profile"


                st.session_state[
                    f"skill_analysis_{learner_id}"
                ] = analysis


                st.success(
                    "Project intelligence analysis completed!"
                )


    # =================================================
    # DISPLAY RESULTS
    # =================================================

    result_key = f"skill_analysis_{learner_id}"

    if result_key in st.session_state:

        results = st.session_state[result_key]

        st.divider()

        st.header("📊 Skill Intelligence Results")


        # =============================================
        # METRICS
        # =============================================

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Identified Skills",
            results["total_skills"]
        )

        col2.metric(
            "Project Supported",
            results["project_supported"]
        )

        col3.metric(
            "Assessment Evaluated",
            results["verified_skills"]
        )

        col4.metric(
            "Needs Validation",
            results["requires_assessment"]
        )


        # =============================================
        # SKILL TABLE
        # =============================================

        st.subheader("Identified Competencies")

        if results["skills"]:

            display_data = []

            for item in results["skills"]:

                display_data.append({

                    "Skill": item["skill"],

                    "Claimed": (
                        "Yes" if item["claimed"] else "No"
                    ),

                    "Project Evidence": (
                        "Yes" if item["project_evidence"] else "No"
                    ),

                    "Semantic Candidate": (
                        "Yes" if item["semantic_candidate"] else "No"
                    ),

                    "Assessment Score": (
                        item["assessment_score"]
                        if item["assessment_score"] is not None
                        else "Not Assessed"
                    ),

                    "Competency": item["competency_level"],

                    "Status": item["verification_status"],

                    "Project Sources": item["project_sources"]

                })


            st.dataframe(
                pd.DataFrame(display_data),
                width="stretch",
                hide_index=True
            )


        # =============================================
        # SEMANTIC CANDIDATES
        # =============================================

        st.divider()

        st.subheader("🔎 Potential Hidden Skills")

        candidates = [
            item
            for item in results["skills"]
            if item["semantic_candidate"]
        ]

        if candidates:

            for item in candidates:

                st.info(
                    f"**{item['skill']}** — "
                    f"Semantic similarity: "
                    f"{item.get('semantic_similarity', 0):.1%}"
                )

                st.caption(
                    "Potential skill only. Additional evidence "
                    "is required before verification."
                )

        else:

            st.info(
                "No additional semantic candidates identified."
            )


        # =============================================
        # COMPETENCY STATUS
        # =============================================

        st.divider()

        st.subheader("🎯 Competency Intelligence")

        for item in results["skills"]:

            with st.expander(item["skill"]):

                st.write(
                    f"**Verification:** "
                    f"{item['verification_status']}"
                )

                st.write(
                    f"**Competency:** "
                    f"{item['competency_level']}"
                )

                if item["assessment_score"] is not None:

                    st.progress(
                        item["assessment_score"] / 100
                    )

                    st.write(
                        f"Assessment score: "
                        f"{item['assessment_score']:.1f}%"
                    )

                else:

                    st.warning(
                        "This skill needs an assessment "
                        "before competency can be evaluated."
                    )


        st.success(
            "Skill Intelligence analysis is ready."
        )


finally:

    db.close()