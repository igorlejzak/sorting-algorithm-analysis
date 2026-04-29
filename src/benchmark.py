import time
import sys
import numpy as np
from src.algorithms import bubble_sort, insertion_sort, merge_sort, heap_sort, shell_sort, quick_sort

ALGORITHMS = {
    "Bubble Sort":    bubble_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort":     merge_sort,
    "Heap Sort":      heap_sort,
    "Shell Sort":     shell_sort,
    "Quick Sort":     quick_sort,
}

SLOW_ALGORITHMS = {"Bubble Sort", "Insertion Sort"}
SLOW_LIMIT = 10_000


def run_benchmark(ratings, sizes):
    results = []

    for n in sizes:
        subset = ratings[:n]
        mean_val = round(float(np.mean(subset)), 4)
        median_val = float(np.median(subset))

        print(f"\n  n = {n:,}")

        for name, func in ALGORITHMS.items():
            if name in SLOW_ALGORITHMS and n > SLOW_LIMIT:
                print(f"    {name:<16} skipped (too slow for n > {SLOW_LIMIT:,})")
                results.append({
                    "algorithm": name,
                    "n": n,
                    "time_s": None,
                    "mean": mean_val,
                    "median": median_val,
                    "sorted_ok": None,
                })
                continue

            sys.setrecursionlimit(max(100_000, n * 2))
            data = list(subset)

            start = time.perf_counter()
            sorted_arr = func(data)
            elapsed = round(time.perf_counter() - start, 4)

            sorted_ok = all(sorted_arr[i] <= sorted_arr[i + 1] for i in range(len(sorted_arr) - 1))

            print(f"    {name:<16} {elapsed:.4f}s  ok={sorted_ok}")

            results.append({
                "algorithm": name,
                "n": n,
                "time_s": elapsed,
                "mean": mean_val,
                "median": median_val,
                "sorted_ok": sorted_ok,
            })

    return results
