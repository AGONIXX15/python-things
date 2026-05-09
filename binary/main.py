


l = [1,2,3,4,4,5,6,7]

left = 0
right = len(l)-1

number = 4

while left <= right:
    mid = (left + right) // 2
    if l[mid] <= number:
        left = mid + 1
    else:
        right = mid - 1

print(left)
