import time

def generador(n: int):
    a = 0
    while a != n:
        yield a
        a += 1



gene = generador(100)

for x in gene:
    print(x)
