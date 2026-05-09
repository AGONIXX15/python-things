
def combination(arr: list[int]) -> list[list[int]]:
    res, ans = [], []

    def dfs(start: int):
        if len(ans) == 2:
            res.append(ans[::])
            return

        for i in range(start, len(arr)):
            ans.append(arr[i])
            dfs(i+1)
            ans.pop()
    dfs(0)
    return res


print(combination([1, 2, 3]))
