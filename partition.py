

def partition(arr: list[int], start: int, end: int):
    i = start-1
    mid = arr[end]
    for j in range(start,end+1):
        if arr[j] < mid:
            i += 1
            arr[i],arr[j] = arr[j],arr[i]
    i += 1
    arr[i],arr[end] = arr[end],arr[i]
    return i

arr = [7,5,4,2,1,6]
partition(arr,0,len(arr)-1)
print(arr)
