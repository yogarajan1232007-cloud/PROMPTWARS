import streamlit as st

from database.db import init_db, SessionLocal

from database.models import (
    Learner,
    LearnerSkill,
    Project,
    Certification,
    CareerGoal
)


# =====================================================
# INITIALIZATION
# =====================================================

st.set_page_config(
    page_title="Learner Profile | SKILLMIND AI",
    page_icon="👤",
    layout="wide"
)

init_db()

db = SessionLocal()


st.title("👤 Learner Profile")

st.caption(
    "Build your professional identity and help SKILLMIND "
    "understand your existing capabilities."
)

st.divider()


# =====================================================
# LEARNER REGISTRATION
# =====================================================

st.subheader("Create Your Profile")

with st.form("learner_registration"):

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input("Full Name")

        email = st.text_input("Email Address")

        education = st.text_input(
            "Education",
            placeholder="BCA, B.Tech, MCA..."
        )

    with col2:

        experience = st.selectbox(
            "Experience Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced",
                "Professional"
            ]
        )

        career = st.selectbox(
            "Target Career",
            [
                "Full Stack Developer",
                "AI Engineer",
                "Data Scientist",
                "Machine Learning Engineer",
                "Frontend Developer",
                "Backend Developer",
                "Cybersecurity Analyst",
                "Cloud Engineer"
            ]
        )

    create_profile = st.form_submit_button(
        "Create Learner Profile",
        width="stretch"
    )

    if create_profile:

        if not name.strip() or not email.strip():

            st.error("Name and email are required.")

        elif "@" not in email:

            st.error("Enter a valid email address.")

        else:

            existing = db.query(Learner).filter(
                Learner.email == email.strip().lower()
            ).first()

            if existing:

                st.warning(
                    "A learner with this email already exists."
                )

            else:

                learner = Learner(

                    name=name.strip(),

                    email=email.strip().lower(),

                    education=education.strip(),

                    experience_level=experience,

                    target_career=career

                )

                db.add(learner)

                db.add(
                    CareerGoal(
                        target_career=career,
                        learner=learner,
                        description="Initial career goal"
                    )
                )

                db.commit()

                st.success(
                    "Learner profile created successfully!"
                )

                st.rerun()


st.divider()


# =====================================================
# SELECT LEARNER
# =====================================================

learners = db.query(Learner).order_by(
    Learner.name
).all()

if not learners:

    st.info(
        "Create your learner profile to access the remaining features."
    )

    db.close()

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

learner = db.query(Learner).filter(
    Learner.id == learner_id
).first()


# =====================================================
# LEARNER OVERVIEW
# =====================================================

st.divider()

st.subheader("Your Professional Identity")

col1, col2, col3 = st.columns(3)

col1.metric("Skills", len(learner.skills))

col2.metric("Projects", len(learner.projects))

col3.metric(
    "Certifications",
    len(learner.certifications)
)

st.write(f"**Name:** {learner.name}")

st.write(f"**Education:** {learner.education or 'Not provided'}")

st.write(f"**Experience:** {learner.experience_level}")

st.write(f"**Target Career:** {learner.target_career}")


# =====================================================
# ADD SKILLS
# =====================================================

st.divider()

st.subheader("🧠 Existing Skills")

with st.form("add_skill_form"):

    col1, col2 = st.columns(2)

    with col1:

        skill_name = st.text_input(
            "Skill Name",
            placeholder="Python, React, SQL..."
        )

    with col2:

        skill_level = st.selectbox(
            "Proficiency Level",
            [
                "Beginner",
                "Basic",
                "Intermediate",
                "Advanced",
                "Expert"
            ]
        )

    add_skill = st.form_submit_button("Add Skill")

    if add_skill:

        if skill_name.strip():

            existing_skill = db.query(
                LearnerSkill
            ).filter(
                LearnerSkill.learner_id == learner_id,
                LearnerSkill.skill_name == skill_name.strip()
            ).first()

            if existing_skill:

                st.warning("This skill already exists.")

            else:

                new_skill = LearnerSkill(

                    learner_id=learner_id,

                    skill_name=skill_name.strip(),

                    claimed_level=skill_level,

                    demonstrated_score=0

                )

                db.add(new_skill)

                db.commit()

                st.success("Skill added successfully!")

                st.rerun()


if learner.skills:

    for skill in learner.skills:

        st.write(
            f"🔹 **{skill.skill_name}** — {skill.claimed_level}"
        )

else:

    st.info("No skills added yet.")


# =====================================================
# ADD PROJECTS
# =====================================================

st.divider()

st.subheader("💻 Projects & Practical Experience")

with st.form("add_project_form"):

    project_name = st.text_input("Project Name")

    description = st.text_area(
        "Project Description",
        placeholder="Explain what you built and how it works..."
    )

    technologies = st.text_input(
        "Technologies Used",
        placeholder="Python, React, FastAPI, SQLite"
    )

    github_url = st.text_input(
        "GitHub Repository URL"
    )

    add_project = st.form_submit_button("Add Project")

    if add_project:

        if project_name.strip():

            project = Project(

                learner_id=learner_id,

                project_name=project_name.strip(),

                description=description,

                technologies=technologies,

                github_url=github_url

            )

            db.add(project)

            db.commit()

            st.success("Project added successfully!")

            st.rerun()


for project in learner.projects:

    with st.expander(project.project_name):

        st.write(project.description)

        st.write(
            f"**Technologies:** {project.technologies}"
        )

        if project.github_url:

            st.write(project.github_url)


# =====================================================
# CERTIFICATIONS
# =====================================================

st.divider()

st.subheader("🏅 Certifications")

with st.form("certification_form"):

    cert_name = st.text_input("Certification Name")

    organization = st.text_input(
        "Issuing Organization"
    )

    credential_url = st.text_input(
        "Credential URL"
    )

    issue_date = st.text_input(
        "Issue Date",
        placeholder="November 2026"
    )

    add_certification = st.form_submit_button(
        "Add Certification"
    )

    if add_certification:

        if cert_name.strip():

            certification = Certification(

                learner_id=learner_id,

                certification_name=cert_name.strip(),

                issuing_organization=organization,

                credential_url=credential_url,

                issue_date=issue_date

            )

            db.add(certification)

            db.commit()

            st.success("Certification added!")

            st.rerun()


for cert in learner.certifications:

    st.write(
        f"🏅 **{cert.certification_name}** "
        f"— {cert.issuing_organization or 'Provider not specified'}"
    )


# =====================================================
# UPDATE CAREER GOAL
# =====================================================

st.divider()

st.subheader("🎯 Career Goals")

new_career = st.selectbox(
    "Update Your Target Career",
    [
        "Full Stack Developer",
        "AI Engineer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer"
    ],
    index=[
        "Full Stack Developer",
        "AI Engineer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer"
    ].index(learner.target_career)
    if learner.target_career in [
        "Full Stack Developer",
        "AI Engineer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer"
    ] else 0
)

if st.button("Update Career Goal"):

    if new_career != learner.target_career:

        learner.target_career = new_career

        db.add(
            CareerGoal(
                learner_id=learner_id,
                target_career=new_career,
                description="Updated career goal"
            )
        )

        db.commit()

        st.success("Career goal updated!")

        st.rerun()


# =====================================================
# CLEANUP
# =====================================================

db.close()