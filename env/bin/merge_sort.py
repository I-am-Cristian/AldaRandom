def merge_sort(arr):
    """
    Notacion Big O: O(n log n) .
    Es un algoritmo de ordenamiento basado en el principio de "divide y vencerás". 
    Divide recursivamente la lista por la mitad hasta tener sublistas de un solo elemento, 
    y luego compara y mezcla (merge) estas sublistas paso a paso para reconstruir una única
    lista final ordenada.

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