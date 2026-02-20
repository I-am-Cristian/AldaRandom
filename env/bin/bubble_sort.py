def bubble_Sort(arr):
    """
    Notacion Big O: O(n^2) en el peor de los casos
    Complejidad especial es O(n) en el mejor de los casos (cuando la lista ya está ordenada)
    Es un algoritmo de ordenamiento que compara cada par de elementos adyacentes y los intercambia
    si están en el orden incorrecto. El proceso se repite hasta que la lista esté ordenada.
    """
    
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n-i-1):
            
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    
    return arr
