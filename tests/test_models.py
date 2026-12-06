
import numpy as np

from src.evaluation import (
    evaluate_regression,
    evaluate_classification
)


def test_regression_evaluation():
    actual = np.array([100, 200, 300])
    predicted = np.array([110, 190, 290])

    results = evaluate_regression(actual, predicted)

    assert results["MAE"] > 0
    assert results["RMSE"] > 0
    assert results["R2"] <= 1


def test_classification_evaluation():
    actual = [0, 1, 1, 0]
    predicted = [0, 1, 0, 0]

    results = evaluate_classification(actual, predicted)

    assert results["accuracy"] == 0.75
    assert len(results["confusion_matrix"]) == 2
