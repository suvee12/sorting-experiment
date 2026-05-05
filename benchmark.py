import time
import csv
import sys
from algorithms.sorting import (bubble_sort, selection_sort, insertion_sort,
                                 merge_sort, quick_sort, heap_sort, builtin_sort,
                                 shell_sort, counting_sort, radix_sort,
                                 bucket_sort, cocktail_sort, tim_sort)
from data.generator import (random_list, sorted_list, reverse_sorted_list,
                             almost_sorted_list, half_sorted_list, flat_list,
                             random_float_list, random_string_list)

SLOW_ALGORITHMS = ["bubble_sort", "selection_sort", "cocktail_sort", "insertion_sort"]
NO_STRINGS_ALGORITHMS = ["counting_sort", "radix_sort", "bucket_sort"]

ALGORITHMS = {
    "bubble_sort": bubble_sort,
    "selection_sort": selection_sort,
    "insertion_sort": insertion_sort,
    "shell_sort": shell_sort,
    "merge_sort": merge_sort,
    "quick_sort": quick_sort,
    "heap_sort": heap_sort,
    "counting_sort": counting_sort,
    "radix_sort": radix_sort,
    "bucket_sort": bucket_sort,
    "cocktail_sort": cocktail_sort,
    "tim_sort": tim_sort,
    "builtin_sort": builtin_sort,
}

GENERATORS = {
    "random": random_list,
    "sorted": sorted_list,
    "reverse": reverse_sorted_list,
    "almost_sorted": almost_sorted_list,
    "half_sorted": half_sorted_list,
    "flat": flat_list,
    "floats": random_float_list,
    "strings": random_string_list,
}

SIZES = [
    (20, 1000),
    (30, 1000),
    (50, 1000),
    (100, 500),
    (500, 10),
    (1000, 5),
    (5000, 1),
    (10000, 1),
    (100000, 1),
    (500000, 1),
    (1000000, 1),
    (10000000, 1),
]

def measure(sort_func, data, repeats=1):
    start = time.perf_counter()
    for _ in range(repeats):
        sort_func(data)
    end = time.perf_counter()
    return round((end - start) / repeats, 8)

def should_skip(algo_name, size, gen_name):
    if size > 10000 and algo_name in SLOW_ALGORITHMS:
        return True
    if gen_name in ["floats", "strings"] and algo_name in NO_STRINGS_ALGORITHMS:
        return True
    if size > 1000 and algo_name == "cocktail_sort":
        return True
    return False

def run():
    rows = []
    done = 0

    for size, repeats in SIZES:
        print(f"\n--- Size: {size} (repeating {repeats}x) ---")

        for gen_name, gen_func in GENERATORS.items():
            data = gen_func(size)
            for algo_name, algo_func in ALGORITHMS.items():
                if should_skip(algo_name, size, gen_name):
                    continue
                try:
                    t = measure(algo_func, data, repeats)
                    rows.append([algo_name, size, gen_name, repeats, t])
                    done += 1
                    print(f"  [{done}] {algo_name} | {gen_name} | {t}s")
                except Exception as e:
                    print(f"  SKIP {algo_name} | {gen_name} | ERROR: {e}")

    with open("results/results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["algorithm", "size", "structure", "repeats", "time"])
        writer.writerows(rows)

    print(f"\nDone! {done} tests saved to results/results.csv")

run()