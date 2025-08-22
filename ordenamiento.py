

def ordenamiento_burbuja(arr):
    n=len(arr)
    operaciones=0
    print(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                operaciones+=1
            operaciones+=1
            print(arr)
    print(f"Numero de operaciones en ordenamiento burbuja: {operaciones}")
    return  arr


def ordenamiento_seleccion(arr):
    n = len(arr)
    operaciones = 0
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
            operaciones += 1
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        operaciones += 1
    return arr


def ordenamiento_mezcla(arr, operaciones=0):
    if len(arr) > 1:
        mit = len(arr) // 2
        arr_izq = arr[:mit]
        arr_der = arr[mit:]

        _, operaciones_izq = ordenamiento_mezcla(arr_izq, operaciones)
        operaciones += operaciones_izq
        _, operaciones_der = ordenamiento_mezcla(arr_der, operaciones)
        operaciones += operaciones_der

        i = j = k = 0
        while i < len(arr_izq) and j < len(arr_der):
            if arr_izq[i] < arr_der[j]:
                arr[k] = arr_izq[i]
                i += 1
            else:
                arr[k] = arr_der[j]
                j += 1
            k += 1
            operaciones += 1

        while i < len(arr_izq):
            arr[k] = arr_izq[i]
            i += 1
            k += 1
            operaciones += 1

        while j < len(arr_der):
            arr[k] = arr_der[j]
            j += 1   # ← corregido
            k += 1
            operaciones += 1

    return arr, operaciones


def ordenamiento_insercion(arr):
    n=len(arr)
    print(arr)
    operaciones=0
    for i in range(1,n):
        key=arr[i]
        j=i-1
        operaciones+=1
        while j>=0 and key <arr[j]:
            operaciones+=1
            arr[j+1]=arr[j]
            j-=1
            print(arr)
        arr[j+1]=key
        operaciones+=1
        print(arr)
    print(f"Numero de operaciones en ordenamiento insercion: {operaciones}")
    return arr


def ordenamiento_mezcla(arr, operaciones=0):
    if len(arr) > 1:
        mit = len(arr) // 2
        arr_izq = arr[:mit]
        arr_der = arr[mit:]

        arr_izq, operaciones_izq = ordenamiento_mezcla(arr_izq, operaciones)
        operaciones += operaciones_izq
        arr_der, operaciones_der = ordenamiento_mezcla(arr_der, operaciones)
        operaciones += operaciones_der

        i = j = 0
        mezclado = []

        # Mezclar mientras haya elementos en ambas mitades
        while i < len(arr_izq) and j < len(arr_der):
            if arr_izq[i] < arr_der[j]:
                mezclado.append(arr_izq[i])
                i += 1
            else:
                mezclado.append(arr_der[j])
                j += 1
            operaciones += 1

        # Agregar lo que sobra de la izquierda
        while i < len(arr_izq):
            mezclado.append(arr_izq[i])
            i += 1
            operaciones += 1

        # Agregar lo que sobra de la derecha
        while j < len(arr_der):
            mezclado.append(arr_der[j])
            j += 1
            operaciones += 1

        return mezclado, operaciones
    
    return arr, 0


def ordenamiento_rapido(arr,operaciones=0):
    if len(arr)<=1:return arr,operaciones
    pivot=arr[len(arr)//2]
    arr_izq=[i for i in arr if i <pivot]
    operaciones+=len(arr_izq)
    arr_mit=[i for i in arr if i ==pivot]
    operaciones+=len(arr_mit)
    arr_der=[i for i in arr if i >pivot]
    operaciones+=len(arr_der)
    arreglo_ordenado_izq,operaciones_izq=ordenamiento_rapido(arr_izq,operaciones)
    operaciones+=operaciones_izq
    arreglo_ordenado_der,operaciones_der=ordenamiento_rapido(arr_der,operaciones)
    operaciones+=operaciones_der
    return arreglo_ordenado_izq+arr_mit+arreglo_ordenado_der,operaciones


    
arr=[9,7,6,5,2]
print(ordenamiento_burbuja(arr))
arr=[9,7,6,5,2]
print(ordenamiento_seleccion(arr))
arr=[9,7,6,5,2]
print(ordenamiento_insercion(arr))
arr=[9,7,6,5,2]
print(ordenamiento_mezcla(arr))
arr=[9,7,6,5,2]
print(ordenamiento_rapido(arr))