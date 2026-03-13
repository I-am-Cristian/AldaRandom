def bubble_sort(arr):
    """
    Big O Notation: O(n^2) in the worst case
    Special complexity: O(n) in the best case (when the list is already sorted)
    It is a sorting algorithm that compares each pair of adjacent elements
    and swaps them if they are in the wrong order. The process is repeated
    until the list is completely sorted.
    """
    
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n-i-1):
            
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
