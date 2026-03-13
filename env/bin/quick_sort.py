def quick_sort(arr):
    """
    Big O Notation: O(n^2) in the worst case (this occurs if the chosen
    "pivot" is always the largest or the smallest element in the list,
    which produces very unbalanced partitions).

    Special complexity: O(n log n) in the best and average cases
    (when the pivot divides the list into two nearly equal halves).
    """
    
    if len(arr) <= 1:
        return arr
    else:
        pivote = arr[len(arr) // 2]
        menores = [x for x in arr if x < pivote]
        iguales = [x for x in arr if x == pivote]
        mayores = [x for x in arr if x > pivote]

        return quick_sort(menores) + iguales + quick_sort(mayores)