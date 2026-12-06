
from src.data_loader import load_petroleum_data


DATA_PATH = "data/processed/petroleum_data_cleaned.csv"


def main():
    df = load_petroleum_data(DATA_PATH)

    print("PETROLEUM MACHINE LEARNING SYSTEM")
    print("=" * 45)

    print("\nDataset Information:")
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    print("\nAvailable Features:")
    print(list(df.columns))

    print("\nFirst five records:")
    print(df.head())


if __name__ == "__main__":
    main()
