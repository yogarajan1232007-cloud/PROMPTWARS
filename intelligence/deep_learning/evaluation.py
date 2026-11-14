import numpy as np
import torch

from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluate_model(model, features, targets):

    model.eval()

    with torch.no_grad():

        inputs = torch.tensor(
            features,
            dtype=torch.float32
        )

        predictions = model(inputs).squeeze().numpy()

    targets = np.asarray(targets, dtype=np.float32).reshape(-1)

    predictions = np.asarray(predictions).reshape(-1)

    mae = mean_absolute_error(targets, predictions)

    rmse = np.sqrt(
        mean_squared_error(targets, predictions)
    )

    return {
        "mae": float(mae),
        "rmse": float(rmse),
        "predictions": predictions.tolist(),
        "actual": targets.tolist()
    }