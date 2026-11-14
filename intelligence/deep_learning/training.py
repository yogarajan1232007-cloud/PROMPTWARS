from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from torch.utils.data import TensorDataset, DataLoader

from intelligence.deep_learning.performance_model import (
    PerformancePredictionModel
)

from intelligence.deep_learning.evaluation import evaluate_model


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_DIR = PROJECT_ROOT / "data" / "deep_learning"

MODEL_PATH = MODEL_DIR / "performance_model.pth"


class ModelTrainer:

    def __init__(self, learning_rate=0.001):

        self.model = PerformancePredictionModel()

        self.learning_rate = learning_rate

        self.optimizer = torch.optim.Adam(
            self.model.parameters(),
            lr=learning_rate
        )

        self.loss_function = nn.MSELoss()

    def train(
        self,
        features,
        targets,
        epochs=100,
        batch_size=8
    ):

        features = np.asarray(features, dtype=np.float32)

        targets = np.asarray(
            targets,
            dtype=np.float32
        ).reshape(-1)

        if len(features) < 10:
            raise ValueError(
                "At least 10 records are required for this training pipeline."
            )

        if len(features) != len(targets):
            raise ValueError(
                "Features and targets must have equal lengths."
            )

        if not np.isfinite(features).all() or not np.isfinite(targets).all():
            raise ValueError("Training data contains invalid values.")

        if np.any((targets < 0) | (targets > 100)):
            raise ValueError("Targets must be between 0 and 100.")

        # Shuffle before splitting.
        rng = np.random.default_rng(42)

        indices = rng.permutation(len(features))

        features = features[indices]
        targets = targets[indices]

        split_index = int(len(features) * 0.8)

        train_x = features[:split_index]
        val_x = features[split_index:]

        train_y = targets[:split_index]
        val_y = targets[split_index:]

        train_dataset = TensorDataset(
            torch.tensor(train_x, dtype=torch.float32),
            torch.tensor(train_y, dtype=torch.float32).reshape(-1, 1)
        )

        loader = DataLoader(
            train_dataset,
            batch_size=batch_size,
            shuffle=True
        )

        for epoch in range(epochs):

            self.model.train()

            for batch_x, batch_y in loader:

                self.optimizer.zero_grad()

                predictions = self.model(batch_x)

                loss = self.loss_function(
                    predictions,
                    batch_y
                )

                loss.backward()

                self.optimizer.step()

        metrics = evaluate_model(
            self.model,
            val_x,
            val_y
        )

        MODEL_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        torch.save(
            self.model.state_dict(),
            MODEL_PATH
        )

        return {
            "success": True,
            "training_records": len(train_x),
            "validation_records": len(val_x),
            "epochs": epochs,
            "mae": metrics["mae"],
            "rmse": metrics["rmse"],
            "model_path": str(MODEL_PATH)
        }

    def load_model(self):

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "No trained model is available."
            )

        self.model.load_state_dict(
            torch.load(
                MODEL_PATH,
                map_location="cpu",
                weights_only=True
            )
        )

        self.model.eval()

        return self.model