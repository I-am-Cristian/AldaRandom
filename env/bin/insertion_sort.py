def insertion_sort(arr):
    """
    Notacion Big O: O(n^2) en el peor de los casos (cuando la lista está ordenada al revés).
    Complejidad especial es O(n) en el mejor de los casos (cuando la lista ya está ordenada).
    Es un algoritmo de ordenamiento que construye el resultado final un elemento a la vez. 
    toma cada elemento de la parte no ordenada y lo inserta en su posición correcta dentro de 
    la porción que ya está ordenada, desplazando los elementos mayores hacia la derecha para hacerle 
    espacio. El proceso se repite hasta acomodar toda la lista.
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
