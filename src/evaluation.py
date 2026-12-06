
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    accuracy_score,
    classification_report,
    confusion_matrix
)

import numpy as np


def evaluate_regression(actual, predicted):
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2": r2_score(actual, predicted)
    }


def evaluate_classification(actual, predicted):
    return {
        "accuracy": accuracy_score(actual, predicted),
        "confusion_matrix": confusion_matrix(
            actual, predicted
        ).tolist(),
        "classification_report": classification_report(
            actual,
            predicted,
            output_dict=True,
            zero_division=0
        )
    }
