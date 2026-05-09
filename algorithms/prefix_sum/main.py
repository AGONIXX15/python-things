lista: list[int] = [1, 2, 3, 4, 5]

prefix: list[int] = [0] * (len(lista) + 1)

for i in range(len(lista)):
    prefix[i+1] = prefix[i] + lista[i]

start: int = 1
end: int = 4
print(prefix[end+1] - prefix[start])
