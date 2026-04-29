import os
import pandas as pd
from src.benchmark import run_benchmark
from src.visualization import plot_results, print_summary_table

DATA_PATH = "data/movies.csv"
SIZES = [10_000, 100_000, 500_000, 1_000_000]


def load_data(path):
    print("Loading data...")
    df = pd.read_csv(path, usecols=["rating"])
    before = len(df)
    df = df.dropna(subset=["rating"])
    after = len(df)
    print(f"Loaded {before:,} records, removed {before - after:,} empty ratings, {after:,} remaining")
    return df["rating"].tolist()


def main():
    os.makedirs("results", exist_ok=True)

    ratings = load_data(DATA_PATH)

    sizes = [n for n in SIZES if n <= len(ratings)]
    if len(ratings) not in sizes:
        sizes.append(len(ratings))

    print(f"\nRunning benchmark on {len(sizes)} dataset sizes: {[f'{n:,}' for n in sizes]}")

    results = run_benchmark(ratings, sizes)

    print_summary_table(results)
    plot_results(results)


if __name__ == "__main__":
    main()
