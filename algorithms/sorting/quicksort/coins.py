from typing import Optional


def min_not_none(a: Optional[int], b: Optional[int]) -> int:
    if a is None:
        return b
    if b is None:
        return a
    return min(a, b)


def ejercicio(coins: list[int], value: int):
    if value == 0:
        return 0
    answer = None
    for coin in coins:
        subproblem = value - coin
        if subproblem < 0:
            continue
        answer = min_not_none(answer, ejercicio(coins, subproblem) + 1)
    return answer


result = ejercicio([1, 4, 5], 13)


print(result)
