# Sorting Algorithm Analysis

Performance comparison of six sorting algorithms applied to a real dataset
of ~1,000,000 IMDb movie ratings.

Built to practice Python data processing and algorithm analysis — inspired by
a similar project done in C++ during university coursework.

## Algorithms
| Algorithm      | Average complexity | Worst case |
|----------------|--------------------|------------|
| Bubble Sort    | O(n²)              | O(n²)      |
| Insertion Sort | O(n²)              | O(n²)      |
| Shell Sort     | O(n log² n)        | O(n²)      |
| Merge Sort     | O(n log n)         | O(n log n) |
| Heap Sort      | O(n log n)         | O(n log n) |
| Quick Sort     | O(n log n)         | O(n²)      |

Bubble Sort and Insertion Sort are skipped for n > 10,000 due to impractical runtime.

## What it does
- Loads and cleans the IMDb dataset (removes empty ratings)
- Runs each algorithm on 4 dataset sizes: 10k, 100k, 500k, 1M records
- Measures execution time and verifies sorting correctness
- Computes mean and median rating for each dataset size
- Generates a performance comparison chart

## Usage
```bash
pip install -r requirements.txt
python main.py
```

## Dataset
IMDb movie ratings (~1,000,000 records).
Source: IMDb Largest Review Dataset (Kaggle).

## Structure
```
src/
  algorithms.py    six sorting implementations
  benchmark.py     timing and correctness checks
  visualization.py chart generation and results table
data/
  movies.csv
results/           generated charts (gitignored)
main.py            entry point
```
