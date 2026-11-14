from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    ForeignKey,
    DateTime,
    UniqueConstraint
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database.db import Base


# =====================================================
# LEARNER
# =====================================================

class Learner(Base):

    __tablename__ = "learners"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    education = Column(String(150))

    target_career = Column(String(150))

    experience_level = Column(String(50))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    skills = relationship(
        "LearnerSkill",
        back_populates="learner",
        cascade="all, delete-orphan"
    )

    projects = relationship(
        "Project",
        back_populates="learner",
        cascade="all, delete-orphan"
    )

    certifications = relationship(
        "Certification",
        back_populates="learner",
        cascade="all, delete-orphan"
    )

    career_goals = relationship(
        "CareerGoal",
        back_populates="learner",
        cascade="all, delete-orphan"
    )

    assessments = relationship(
        "Assessment",
        back_populates="learner",
        cascade="all, delete-orphan"
    )

    learning_progress = relationship(
        "LearningProgress",
        back_populates="learner",
        cascade="all, delete-orphan"
    )


# =====================================================
# LEARNER SKILLS
# =====================================================

class LearnerSkill(Base):

    __tablename__ = "learner_skills"

    __table_args__ = (
        UniqueConstraint(
            "learner_id",
            "skill_name",
            name="unique_learner_skill"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    skill_name = Column(String(100), nullable=False)

    claimed_level = Column(String(50))

    demonstrated_score = Column(Float, default=0)

    learner = relationship(
        "Learner",
        back_populates="skills"
    )


# =====================================================
# PROJECTS
# =====================================================

class Project(Base):

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    project_name = Column(String(200), nullable=False)

    description = Column(Text)

    technologies = Column(Text)

    github_url = Column(String(300))

    learner = relationship(
        "Learner",
        back_populates="projects"
    )


# =====================================================
# CERTIFICATIONS
# =====================================================

class Certification(Base):

    __tablename__ = "certifications"

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    certification_name = Column(String(200), nullable=False)

    issuing_organization = Column(String(200))

    credential_url = Column(String(300))

    issue_date = Column(String(50))

    learner = relationship(
        "Learner",
        back_populates="certifications"
    )


# =====================================================
# CAREER GOALS
# =====================================================

class CareerGoal(Base):

    __tablename__ = "career_goals"

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    target_career = Column(String(150), nullable=False)

    description = Column(Text)

    status = Column(
        String(30),
        default="Active"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    learner = relationship(
        "Learner",
        back_populates="career_goals"
    )


# =====================================================
# ASSESSMENTS
# =====================================================

class Assessment(Base):

    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    skill_name = Column(String(100), nullable=False)

    score = Column(Float, default=0)

    total_marks = Column(Float, default=100)

    difficulty = Column(String(50))

    feedback = Column(Text)

    completed_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    learner = relationship(
        "Learner",
        back_populates="assessments"
    )


# =====================================================
# LEARNING PROGRESS
# =====================================================

class LearningProgress(Base):

    __tablename__ = "learning_progress"

    id = Column(Integer, primary_key=True, index=True)

    learner_id = Column(
        Integer,
        ForeignKey("learners.id"),
        nullable=False
    )

    skill_name = Column(String(100), nullable=False)

    resource_name = Column(String(200))

    status = Column(
        String(50),
        default="Not Started"
    )

    completion_percentage = Column(
        Float,
        default=0
    )

    time_spent_minutes = Column(
        Integer,
        default=0
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    learner = relationship(
        "Learner",
        back_populates="learning_progress"
    )