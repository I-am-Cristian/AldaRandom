def selection_sort(arr):
    """
    Notacion Big O: O(n^2) en el peor de los casos.
    Complejidad especial es O(n^2) en el mejor de los casos (incluso si la lista ya está ordenada, 
    el algoritmo siempre debe escanear todos los elementos restantes para confirmar cuál es el menor).
    Es un algoritmo de ordenamiento que busca el elemento más pequeño de la parte no ordenada de la lista 
    y lo intercambia para colocarlo al final de la parte que ya está ordenada. 
    El proceso se repite hasta que toda la lista quede ordenada.
    """
    n = len(arr)
        
    for i in range(n):
        min = i
        for j in range(i+1, n):
            if arr[j] < arr[min]:
                min = j
        arr[i], arr[min] = arr[min], arr[i]
        
    return arr
