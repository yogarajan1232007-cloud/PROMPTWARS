"""
SkillMind AI - Deep Learning Module.

Deep-learning components are imported only when explicitly requested.
This prevents unnecessary initialization during normal application use.
"""

__all__ = [
    "PerformancePredictionModel",
    "PerformancePredictor",
]


def __getattr__(name):

    if name == "PerformancePredictionModel":
        from intelligence.deep_learning.performance_model import (
            PerformancePredictionModel
        )
        return PerformancePredictionModel

    if name == "PerformancePredictor":
        from intelligence.deep_learning.predictor import (
            PerformancePredictor
        )
        return PerformancePredictor

    raise AttributeError(
        f"module {__name__!r} has no attribute {name!r}"
    )