
lista = [1,2,0,5,-1,9 ]

maximum,curr = 0,0
for i in range(len(lista)):
    curr = max(0, curr + lista[i])
    maximum = max(maximum,curr)

print(maximum)
