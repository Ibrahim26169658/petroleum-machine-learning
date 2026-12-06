
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def train_well_clustering(data, n_clusters=3):
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(data)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(scaled_data)

    return model, scaler, clusters
