def merge_sort(arr):
    """
    Big O Notation: O(n log n).

    It is a sorting algorithm based on the "divide and conquer" principle.
    It recursively divides the list into halves until sublists of a single
    element are obtained. Then, it compares and merges these sublists step
    by step to reconstruct one final sorted list.
    """
    
    if len(arr) > 1:
        
        medio = len(arr) // 2
        mitad_izquierda = arr[:medio]
        mitad_derecha = arr[medio:]
        
        merge_sort(mitad_izquierda)
        merge_sort(mitad_derecha)

        i = 0 
        j = 0 
        k = 0 
        
        while i < len(mitad_izquierda) and j < len(mitad_derecha):
            if mitad_izquierda[i] < mitad_derecha[j]:
                arr[k] = mitad_izquierda[i]
                i += 1
            else:
                arr[k] = mitad_derecha[j]
                j += 1
            k += 1
            
        while i < len(mitad_izquierda):
            arr[k] = mitad_izquierda[i]
            i += 1
            k += 1
            
        while j < len(mitad_derecha):
            arr[k] = mitad_derecha[j]
            j += 1
            k += 1
            
    return arr