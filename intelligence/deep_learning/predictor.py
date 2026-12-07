from intelligence.deep_learning.dataset_builder import (
    DeepLearningDatasetBuilder
)


class PerformancePredictor:

    MINIMUM_RECORDS = 30

    def __init__(self):
        self.dataset_builder = DeepLearningDatasetBuilder()

    def predict(self, assessments):

        dataset = self.dataset_builder.build(assessments)

        if dataset["records"] < self.MINIMUM_RECORDS:
            return {
                "status": "INSUFFICIENT_DATA",
                "message": (
                    "More assessment history is required "
                    "before reliable performance prediction."
                ),
                "available_records": dataset["records"],
                "required_records": self.MINIMUM_RECORDS,
                "prediction": None,
            }

        return {
            "status": "READY_FOR_TRAINING",
            "available_records": dataset["records"],
            "prediction": None,
        }