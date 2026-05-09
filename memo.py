
memo = {}

def f(i: int, last_value: int, array: list[int]) -> int:

    if len(array) == 0: return 1
    if i >= len(array): return int(1e7)
    elif i >= len(array): return int(1e7)
    cop = array[::]
    value = array[i]
    array.pop(i)
    a = f(i+1,value,array)
    b = f(i+1,last_value, cop)
    return min(a,b)
        

print(f(0,-1,[1,2,1,2,3]))
