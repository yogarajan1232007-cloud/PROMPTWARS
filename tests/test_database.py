from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database.db import Base
from database.models import Learner, LearnerSkill


def test_learner_creation():

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=engine)

    TestSession = sessionmaker(bind=engine)

    session = TestSession()

    learner = Learner(
        name="Arun",
        email="arun@example.com",
        education="Undergraduate",
        target_career="Full Stack Developer",
        experience_level="Beginner"
    )

    session.add(learner)
    session.commit()

    result = session.query(Learner).first()

    assert result.name == "Arun"
    assert result.target_career == "Full Stack Developer"

    session.close()