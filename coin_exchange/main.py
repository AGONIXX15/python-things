


def exchange(coins: list[int], money: int) -> int:

    dp: list[int] = [1e9] * (money+1)
    dp[0] = 0


    for i in range(1,len(dp)):
        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i-coin] + 1)
    return dp[money]


print(exchange([1,2,3,4,5,6], 35))

# 1200
# 1000 
# 100
# 600
# 

# suma_elemns = A[0] | 1 | 1
