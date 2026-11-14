from database.db import SessionLocal
from database.models import Learner, Assessment

from intelligence.learner_features import LearnerFeatureExtractor

from intelligence.deep_learning.predictor import PerformancePredictor


class PerformanceAgent:

    def __init__(self):

        self.feature_extractor = LearnerFeatureExtractor()
        self.deep_learning_predictor = PerformancePredictor()

    def analyze_learner(self, learner_id):

        db = SessionLocal()

        try:

            learner = db.query(Learner).filter(
                Learner.id == learner_id
            ).first()

            if learner is None:
                raise ValueError("Learner not found.")

            assessments = db.query(Assessment).filter(
                Assessment.learner_id == learner_id
            ).order_by(
                Assessment.completed_at.asc()
            ).all()

            deep_learning_analysis = (
                self.deep_learning_predictor.predict(assessments)
            )

            if not assessments:

                return {
                    "learner_id": learner_id,
                    "total_assessments": 0,
                    "skill_insights": [],
                    "history": [],
                    "deep_learning": deep_learning_analysis
                }

            history = self.feature_extractor.extract(
                assessments
            )

            skill_insights = []

            for skill, group in history.groupby("skill"):

                scores = group["score"].tolist()

                average_score = round(
                    sum(scores) / len(scores), 2
                )

                first_score = scores[0]
                latest_score = scores[-1]

                improvement = round(
                    latest_score - first_score, 2
                )

                if len(scores) < 2:
                    trend = "Insufficient History"

                elif improvement > 5:
                    trend = "Improving"

                elif improvement < -5:
                    trend = "Declining"

                else:
                    trend = "Stable"

                if latest_score < 50:
                    recommendation = "Needs More Practice"

                elif latest_score < 75:
                    recommendation = "Continue Practicing"

                else:
                    recommendation = "Ready for Advanced Practice"

                skill_insights.append({

                    "skill": skill,
                    "assessment_count": len(scores),
                    "average_score": average_score,
                    "latest_score": latest_score,
                    "improvement": improvement,
                    "trend": trend,
                    "recommendation": recommendation

                })

            return {

                "learner_id": learner_id,
                "total_assessments": len(assessments),
                "skill_insights": skill_insights,
                "history": history.to_dict("records"),
                "deep_learning": deep_learning_analysis

            }

        finally:

            db.close()