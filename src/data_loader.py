
import pandas as pd


def load_petroleum_data(file_path):
    """Load petroleum production data from a CSV file."""
    return pd.read_csv(file_path)
