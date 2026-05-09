
# 0, 1
# a0 = 0
# a1 = 1
# an = an-1 + an-2
# r² = r + 1
# r² -r -1 = 0
# (1 +/- sqrt(5))/2
# r0 = (1 + sqrt(5))/2
# r1 = (1 - sqrt(5))/2
# an = Ar0^n + Br1^n
# 0 =  A + B
# 1 = Ar0 + Br1
# -B = A
# 1 = -Br0 + Br1
# 1 = B(-r0 + r1)
# 1 = B(-1 - sqrt(5) + 1 - sqrt(5) )/2
# 1 = B( -2sqrt(5) )/2
# 1 = -Bsqrt(5)
# 1/sqrt(5) = -B
# -1/sqrt(5) = B
# 1/sqrt(5) = A

# import math as m
# r0: float = (1 + m.sqrt(5))/2
# r1: float = (1 - m.sqrt(5))/2
# A: float = 1/m.sqrt(5)
# B: float = -1/m.sqrt(5)

# n: int = int(input("ingrese el numero de fibonacci que quiere hallar: "))

# resultado: int = int(A*r0**n + B*r1**n)
# print(f"el numero de fibonacci fue: {resultado}")

# def permutation(arr: list[int]) -> list[list[int]]:
#     ans: list[list[int]] = []
#     res: list[int] = []

#     def helper() -> None:
#         if len(res) == len(arr):
#             ans.append(res.copy())
#             return
#         for n in arr:
#             if n not in res:
#                 res.append(n)
#                 helper()
#                 res.pop()
#     helper()
#     return ans


# print(permutation([1, 2, 3]))

# def subset(arr: list[int]) -> list[list[int]]:
#     ans: list[list[int]] = []
#     res: list[int] = []

#     def helper(start: int) -> None:
#         ans.append(res.copy())
#         for i in range(start, len(arr)):
#             res.append(arr[i])
#             helper(i+1)
#             res.pop()
#     helper(0)
#     return ans


# print(subset([1, 2, 3]))


# def combinations(arr: list[int], r: int) -> list[list[int]]:
#     ans: list[list[int]] = []
#     res: list[int] = []

#     def helper(start: int) -> None:
#         if len(res) == r:
#             ans.append(res.copy())

#         for i in range(start, len(arr)):
#             res.append(arr[i])
#             helper(i+1)
#             res.pop()
#     helper(0)
#     return ans


# print(combinations([1, 2, 3], 2))
