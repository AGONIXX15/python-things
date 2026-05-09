

# [1,2,3] = [[3,2,1],[3,1,2], [2,3,1],[2,1,3] [1,2,3], [1,3,2]]

def perm(arr: list[int]) -> list[list[int]]:


    res,ans = [], []
    def helper():
        if len(ans) == len(arr):
            res.append(ans[::])
            return
        
        for n in arr:
            if n not in ans:
                ans.append(n)
                helper()
                ans.pop()
    helper()
    return res



print(perm([1,2,3]))

