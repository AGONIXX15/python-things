
def binary_search(arr: list[int], target: int) -> int:
    left: int = 0
    right: int = len(arr)-1
    while left <= right:
        mid: int = (left + right)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


array: list[int] = [1, 2, 3, 4, 5, 6, 100, 300]

print(binary_search(array, 100))

# block: list[bytearray] = []
# while True:
#     try:
#         # Attempt to allocate a large block of memory
#         block.append(bytearray(1000000000))
#     except MemoryError:
#         print("Memory error occurred")

