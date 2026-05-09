
def map_pair(string: str) -> tuple[int,int]:
    lst = string.split(" ")
    return (int(lst[0]), int(lst[1]))

def brute_force(i,s,result,lst, memo):
    if (i,s) in memo: return memo[(i,s)]
    if i >= len(lst): return result

    memo[(i,s)] = max(brute_force(i+1,s,result,lst,memo),
                      brute_force(i+1,s * (1 - lst[i][1]/100),result,lst,memo))
    return memo[(i,s)]

t = int(input())
while t != 0:
    t -= 1
    n = int(input())
    tuples = []
    for i in range(n):
        string = input().split(" ")
        tuples.append((int(string[0]), int(string[1])))
    print(brute_force(0,0.0,0.0,tuples,{}))


