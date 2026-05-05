import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("results/results.csv")

os.makedirs("results/graphs", exist_ok=True)

# ===== GRAPH 1: All algorithms on random integers by size =====
plt.figure(figsize=(12, 6))
fast_algos = ["merge_sort", "quick_sort", "heap_sort", "shell_sort", "tim_sort", "builtin_sort", "radix_sort", "bucket_sort"]
data = df[df["structure"] == "random"]
for algo in fast_algos:
    algo_data = data[data["algorithm"] == algo].sort_values("size")
    plt.plot(algo_data["size"], algo_data["time"], marker="o", label=algo)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Fast Algorithms on Random Integers")
plt.legend()
plt.xscale("log")
plt.yscale("log")
plt.grid(True)
plt.savefig("results/graphs/fast_algorithms_random.png")
plt.close()
print("Graph 1 done!")

# ===== GRAPH 2: Slow algorithms on random integers =====
plt.figure(figsize=(12, 6))
slow_algos = ["bubble_sort", "selection_sort", "insertion_sort", "cocktail_sort"]
data = df[df["structure"] == "random"]
for algo in slow_algos:
    algo_data = data[data["algorithm"] == algo].sort_values("size")
    plt.plot(algo_data["size"], algo_data["time"], marker="o", label=algo)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Slow Algorithms on Random Integers")
plt.legend()
plt.grid(True)
plt.savefig("results/graphs/slow_algorithms_random.png")
plt.close()
print("Graph 2 done!")

# ===== GRAPH 3: All structures for merge sort =====
plt.figure(figsize=(12, 6))
structures = ["random", "sorted", "reverse", "almost_sorted", "half_sorted", "flat"]
data = df[df["algorithm"] == "merge_sort"]
for struct in structures:
    s_data = data[data["structure"] == struct].sort_values("size")
    plt.plot(s_data["size"], s_data["time"], marker="o", label=struct)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Merge Sort on Different Data Structures")
plt.legend()
plt.xscale("log")
plt.yscale("log")
plt.grid(True)
plt.savefig("results/graphs/merge_sort_structures.png")
plt.close()
print("Graph 3 done!")

# ===== GRAPH 4: All structures for quick sort =====
plt.figure(figsize=(12, 6))
data = df[df["algorithm"] == "quick_sort"]
for struct in structures:
    s_data = data[data["structure"] == struct].sort_values("size")
    plt.plot(s_data["size"], s_data["time"], marker="o", label=struct)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Quick Sort on Different Data Structures")
plt.legend()
plt.xscale("log")
plt.yscale("log")
plt.grid(True)
plt.savefig("results/graphs/quick_sort_structures.png")
plt.close()
print("Graph 4 done!")

# ===== GRAPH 5: Integer vs Float vs String comparison =====
plt.figure(figsize=(12, 6))
type_structures = ["random", "floats", "strings"]
data = df[df["algorithm"] == "tim_sort"]
for struct in type_structures:
    s_data = data[data["structure"] == struct].sort_values("size")
    plt.plot(s_data["size"], s_data["time"], marker="o", label=struct)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Tim Sort: Integer vs Float vs String")
plt.legend()
plt.xscale("log")
plt.yscale("log")
plt.grid(True)
plt.savefig("results/graphs/timsort_data_types.png")
plt.close()
print("Graph 5 done!")

# ===== GRAPH 6: Counting sort vs others on flat lists =====
plt.figure(figsize=(12, 6))
algos = ["counting_sort", "radix_sort", "merge_sort", "tim_sort", "builtin_sort"]
data = df[df["structure"] == "flat"]
for algo in algos:
    algo_data = data[data["algorithm"] == algo].sort_values("size")
    plt.plot(algo_data["size"], algo_data["time"], marker="o", label=algo)
plt.xlabel("List Size")
plt.ylabel("Time (seconds)")
plt.title("Algorithms on Flat Lists (Few Distinct Values)")
plt.legend()
plt.xscale("log")
plt.yscale("log")
plt.grid(True)
plt.savefig("results/graphs/flat_list_comparison.png")
plt.close()
print("Graph 6 done!")

print("\nAll graphs saved to results/graphs/")