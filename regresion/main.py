

precio: list[float] = [1e5, 1.1e5, 1.3e5, 1.05e5, 1.4e5, 2e5]
metros_cuadrados: list[float] = [10, 20, 25, 30, 40, 50]

# y = wx + b
# dy/dw = x
# dy/db = 

def regresion_lineal(x: list[float], y: list[float]):
    w: float = 0
    b: float = 0
    for i in range(len(x)):
        z: float = w*x[i] + b
        if z == y[i]:
            continue
        error: float = y[i] - z
        w = error**2


