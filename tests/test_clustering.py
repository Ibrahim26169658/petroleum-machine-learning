
import numpy as np

from src.clustering import train_well_clustering


def test_well_clustering():
    data = np.array([
        [100, 80],
        [150, 75],
        [200, 70],
        [800, 30],
        [850, 25],
        [900, 20]
    ])

    model, scaler, clusters = train_well_clustering(
        data,
        n_clusters=3
    )

    assert len(clusters) == 6
    assert len(set(clusters)) == 3
    assert model.n_clusters == 3
