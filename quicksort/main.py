

def partition(arr: list[int], left: int, right: int):
    i: int = left-1
    pivot: int = arr[right]
    for j in range(left,right+1):
        if arr[j] < pivot:
            i += 1
            arr[i],arr[j] = arr[j], arr[i]
    i += 1
    arr[i], arr[right] = arr[right], arr[i]
    return i

    



def quicksort(arr: list[int], left: int, right: int):

    if right <= left: return

    pivot = partition(arr,left,right)
    quicksort(arr,left,pivot-1)
    quicksort(arr,pivot+1,right)


arr = [10,8,3,2,5,7]

quicksort(arr,0,len(arr)-1)
print(arr)
