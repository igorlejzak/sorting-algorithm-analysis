import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def plot_results(results):
    df = pd.DataFrame(results)
    df_timed = df[df["time_s"].notna()]

    algorithms = df_timed["algorithm"].unique()
    colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))

    plt.figure(figsize=(12, 6))
    for algo, color in zip(algorithms, colors):
        subset = df_timed[df_timed["algorithm"] == algo]
        plt.plot(subset["n"], subset["time_s"], marker="o", label=algo, color=color, linewidth=2)

    plt.xlabel("Dataset size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Sorting Algorithm Performance — IMDb Dataset")
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/sorting_comparison.png", dpi=150)
    plt.show()
    print("Chart saved to results/sorting_comparison.png")


def print_summary_table(results):
    df = pd.DataFrame(results)

    print("\n" + "=" * 70)
    print("RESULTS SUMMARY")
    print("=" * 70)
    print(f"{'Algorithm':<18} {'n':>10} {'Time (s)':>10} {'Mean':>8} {'Median':>8}")
    print("-" * 70)

    for _, row in df.iterrows():
        time_str = f"{row['time_s']:.4f}" if row["time_s"] is not None else "skipped"
        print(f"{row['algorithm']:<18} {int(row['n']):>10,} {time_str:>10} {row['mean']:>8.2f} {row['median']:>8.1f}")

    print("=" * 70)
