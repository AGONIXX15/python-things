
def knapsack(weights: list[int], values: list[int], W: int):
    n: int = len(values)
    dp: list[list[int]] = [[0] * (W+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1, W+1):
            if weights[i-1] <= j:
                dp[i][j] = max(dp[i-1][j], dp[i-1]
                               [j - weights[i-1]] + values[i-1])
            else:
                dp[i][j] = dp[i-1][j]

    for row in dp:
        print(row)
    return dp[n][W]


def knapsack_recursive(weights: list[int], values: list[int], W: int):
    max_value = float("-inf")

    def helper(index: int, curr_value: int, weight: int) -> None:
        nonlocal max_value
        if weight > W:
            return
        if index >= len(values):
            max_value = max(max_value, curr_value)
            return

        max_value = max(max_value, curr_value)
        helper(index+1, curr_value + values[index], weight + weights[index])
        helper(index+1, curr_value, weight)
    helper(0, 0, 0)
    return max_value


values = [8, 9, 0, 5]
weights = [1, 2, 3, 2]
W = 4

print(knapsack(weights, values, W))
