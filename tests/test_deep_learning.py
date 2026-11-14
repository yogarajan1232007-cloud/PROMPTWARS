import torch

from intelligence.deep_learning.performance_model import (
    PerformancePredictionModel
)

from intelligence.deep_learning.predictor import PerformancePredictor


def test_model_output_shape():

    model = PerformancePredictionModel()

    sample = torch.tensor([
        [50, 40, 10, 2, 1],
        [70, 60, 10, 3, 2],
    ], dtype=torch.float32)

    output = model(sample)

    assert output.shape == (2, 1)

    assert torch.all(output >= 0)

    assert torch.all(output <= 100)


def test_insufficient_data():

    predictor = PerformancePredictor()

    result = predictor.predict([])

    assert result["status"] == "INSUFFICIENT_DATA"

    assert result["prediction"] is None

    assert result["available_records"] == 0