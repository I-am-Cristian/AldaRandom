def insertion_sort(arr):
    """
    Big O Notation: O(n^2) in the worst case (when the list is in reverse order).
    Special complexity: O(n) in the best case (when the list is already sorted).

    It is a sorting algorithm that builds the final sorted list one element at a time.
    It takes each element from the unsorted part and inserts it into its correct
    position within the already sorted portion, shifting larger elements to the
    right to make space. The process repeats until the entire list is sorted.
    """
    n = len(arr)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
