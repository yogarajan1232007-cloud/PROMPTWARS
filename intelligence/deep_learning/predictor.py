import numpy as np
import torch

from intelligence.deep_learning.dataset_builder import (
    DeepLearningDatasetBuilder
)

from intelligence.deep_learning.performance_model import (
    PerformancePredictionModel
)


class PerformancePredictor:

    MINIMUM_RECORDS = 30

    def __init__(self):

        self.dataset_builder = DeepLearningDatasetBuilder()

        self.model = PerformancePredictionModel()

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

        # Training and validation will be added
        # after we have sufficient assessment history.

        return {
            "status": "READY_FOR_TRAINING",
            "available_records": dataset["records"],
            "prediction": None,
        }