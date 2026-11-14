import pandas as pd


class LearnerFeatureExtractor:

    def extract(self, assessments):

        if not assessments:
            return pd.DataFrame()

        records = []

        for assessment in assessments:

            total = assessment.total_marks or 100

            percentage = (
                assessment.score / total * 100
                if total > 0 else 0
            )

            percentage = max(0, min(100, percentage))

            records.append({
                "skill": assessment.skill_name,
                "score": percentage,
                "difficulty": assessment.difficulty or "Beginner",
                "completed_at": assessment.completed_at
            })

        df = pd.DataFrame(records)

        df["completed_at"] = pd.to_datetime(
            df["completed_at"]
        )

        df = df.sort_values("completed_at")

        df["previous_score"] = (
            df.groupby("skill")["score"].shift(1)
        )

        df["score_change"] = (
            df["score"] - df["previous_score"]
        )

        df["attempt_number"] = (
            df.groupby("skill").cumcount() + 1
        )

        return df