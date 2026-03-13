def selection_sort(arr):
    """
    Big O Notation: O(n^2) in the worst case.

    Special complexity: O(n^2) in the best case (even if the list is already
    sorted, the algorithm must still scan all remaining elements to confirm
    which one is the smallest).

    It is a sorting algorithm that repeatedly finds the smallest element in
    the unsorted part of the list and swaps it with the first element of the
    unsorted section, effectively extending the sorted portion of the list.
    The process continues until the entire list is sorted.
    """
    n = len(arr)
        
    for i in range(n):
        min = i
        for j in range(i+1, n):
            if arr[j] < arr[min]:
                min = j
        arr[i], arr[min] = arr[min], arr[i]
        
    return arr
