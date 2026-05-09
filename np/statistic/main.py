

def promedio(arr: list[int]) -> float:
    return sum(arr)/len(arr)


def varianza(arr: list[int]) -> float:

    prom = promedio(arr)

    sum = 0
    for x in arr:
        sum += (x-prom)**2

    return sum/len(arr)




# sorted data and the value of the middle if is odd 
# else took the 2 values of the middle and take the prom
def mediana(arr: list[int]) -> float:
    arr_sorted = sorted(arr)
    n: int = len(arr)//2

    if len(arr) % 2 == 1:
        return arr_sorted[n]
    else:
        return (arr_sorted[n] + arr_sorted[n-1])/2

def desviacion_standar(arr: list[int]) -> float:
    return varianza(arr) ** 0.5

def moda(arr: list[int]) -> float:
    hashmap = dict()
    
    count = 0
    maximum: float = -1e9

    for x in arr:
        if x not in hashmap:
            hashmap[x] = 1
        else:
            hashmap[x] += 1

        if count < hashmap[x]:
            count = hashmap[x]
            maximum = x

    return maximum


# CV
def coeficiente_variacion(arr: list[int]) -> float:
    return desviacion_standar(arr)/promedio(arr) * 100



def percentil(arr: list[int], per: int) -> float:
    arr_sorted = sorted(arr)
    i: float = per/100 * (len(arr_sorted)+1)

    index: int = int(i)
    decimal: float = i - index

    if index <= 0:
        return arr_sorted[0]

    if index >= len(arr_sorted):
        return arr_sorted[-1]
    return arr_sorted[index-1] + decimal*(arr_sorted[index] - arr_sorted[index-1])

def covarianza(arr1: list[int], arr2: list[int]) -> float:
    prom1 = promedio(arr1)
    prom2 = promedio(arr2)
    suma = 0
    for i in range(len(arr1)):
        suma += (arr1[i]-prom1)*(arr2[i]-prom2)
    return suma/len(arr1)


def correlacion(arr1: list[int], arr2: list[int]) -> float:
    return covarianza(arr1,arr2)/(desviacion_standar(arr1) * desviacion_standar(arr2))


print(correlacion([1,2,3,4],[1,4,9,16]))
