import random
import time

from env.bin.bubble_sort import bubble_sort
from env.bin.selection_sort import selection_sort
from env.bin.insertion_sort import insertion_sort
from env.bin.merge_sort import merge_sort
from env.bin.quick_sort import quick_sort


# tamaños de entrada
input_sizes = [100, 200, 500, 1000, 2000]


# diccionario para guardar resultados
results = {

    "Bubble": [],
    "Selection": [],
    "Insertion": [],
    "Merge": [],
    "Quick": []

}


def measure_time(sort_function, arr):

    start = time.perf_counter()

    sort_function(arr)

    end = time.perf_counter()

    return end - start


# experimento principal

for size in input_sizes:

    print(f"Testing size: {size}")

    arr = [random.randint(0, 10000) for _ in range(size)]

    results["Bubble"].append(
        measure_time(bubble_sort, arr.copy())
    )

    results["Selection"].append(
        measure_time(selection_sort, arr.copy())
    )

    results["Insertion"].append(
        measure_time(insertion_sort, arr.copy())
    )

    results["Merge"].append(
        measure_time(merge_sort, arr.copy())
    )

    results["Quick"].append(
        measure_time(quick_sort, arr.copy())
    )


print(results)