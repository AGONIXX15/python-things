from math import ceil, floor
def equation(n: int, sum: int, index: int) -> tuple[float,float]:
    b = -5 -2*n+2*index
    c = -n**2 -2*n +2*index -5 +index**2 + sum*2 -3*index
    x1 = (-b - (b**2 -4*c)**0.5)/2
    x2 = (-b + (b**2 -4*c)**0.5)/2
    return x1,x2

print(equation(6,10,1))

