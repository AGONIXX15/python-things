
def knapsack(weights: list[int], values:list[int], k: int) -> int:

    n: int = len(weights)

    dp: list[list[int]] = [[0] * (k+1) for i in range(n+1)]
    
    for i in range(1,n+1):
        for j in range(k+1):
            if weights[i-1] <= j:
                dp[i][j] = max(dp[i-1][j],dp[i-1][j - weights[i-1]] + values[i-1])
            else:
                dp[i][j] = dp[i-1][j]
    return dp[n][k]


print(knapsack([1,2], [3,4], 2)) 


