def quick_sort(arr):
    """
    Notacion Big O: O(n^2) en el peor de los casos (ocurre si el "pivote" 
    elegido es siempre el número más grande o el más pequeño de la lista, 
    lo que crea divisiones muy desiguales).
    Complejidad especial es O(n log n) en el mejor y en el caso promedio 
    (cuando el pivote logra dividir la lista en dos mitades casi iguales).
    """
    
    if len(arr) <= 1:
        return arr
    else:
        pivote = arr[len(arr) // 2]
        menores = [x for x in arr if x < pivote]
        iguales = [x for x in arr if x == pivote]
        mayores = [x for x in arr if x > pivote]

        return quick_sort(menores) + iguales + quick_sort(mayores)