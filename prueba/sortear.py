
lista = [("sebastian", 22, 10.23), ("felipe", 22, 11.23), ("algo", 15, 9.28)]

lista.sort(key=lambda x: x[2])
print(lista)

# for i in range(len(lista)):
#     for j in range(i, len(lista)):
#         if lista[i] > lista[j]:
#             lista[i], lista[j] = lista[j], lista[i]


# def quicksort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[0]
#     left = [x for x in arr[1:] if x < pivot]
#     right = [x for x in arr[1:] if x >= pivot]
#     return quicksort(left) + [pivot] + quicksort(right)


# lista = quicksort(lista)
# print(lista)

