import numpy as np
import pandas as pd

from intelligence.learner_features import LearnerFeatureExtractor


class DeepLearningDatasetBuilder:

    def __init__(self):
        self.extractor = LearnerFeatureExtractor()

    def build(self, assessments):

        df = self.extractor.extract(assessments)

        if df.empty:
            return {
                "features": np.empty((0, 5), dtype=np.float32),
                "targets": np.empty((0,), dtype=np.float32),
                "records": 0,
            }

        difficulty_map = {
            "Beginner": 1,
            "Intermediate": 2,
            "Advanced": 3,
        }

        df["difficulty_level"] = (
            df["difficulty"]
            .map(difficulty_map)
            .fillna(1)
        )

        df["previous_score"] = (
            df["previous_score"].fillna(0)
        )

        df["score_change"] = (
            df["score_change"].fillna(0)
        )

        features = df[
            [
                "score",
                "previous_score",
                "score_change",
                "attempt_number",
                "difficulty_level",
            ]
        ].to_numpy(dtype=np.float32)

        targets = df["score"].to_numpy(dtype=np.float32)

        return {
            "features": features,
            "targets": targets,
            "records": len(df),
        }