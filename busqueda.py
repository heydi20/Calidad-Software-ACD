import time

def busqueda_lineal(arr,objetivo):
    for i in range(len(arr)):
        if arr[i]==objetivo:
            return i
        
def busqueda_binaria_interativa(arr,aobjetivo):
    izq,der=0,len(arr)-1

    while izq<=der:
        mit=(izq+der)//2
        if arr[mit] == aobjetivo:return mit
        elif arr[mit]< aobjetivo:izq=mit+1
        else:der =mit-1
    return -1


def busqueda_binaria_rcursiva(arr,objeto,izq=0,der=None):
    if not der:der=len(arr)-1
    if izq>der:return-1
    mit=(izq+der)//2
    if arr[mit] ==objeto : return mit
    if arr[mit] <objeto: return busqueda_binaria_rcursiva(arr,objeto,mit +1,der)
    else:return busqueda_binaria_rcursiva(arr,objeto,izq,mit-1)


arr=[4,5,3,8,9] 
#O(n)
print(busqueda_lineal(arr,9))
#O(log n)
print(busqueda_binaria_interativa(arr,9))
#O(log n)
print(busqueda_binaria_rcursiva(arr,9))