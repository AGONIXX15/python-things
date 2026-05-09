string: str = "aaabbbccca"
# 3a3b3c1a


ans: list[tuple[str,int]] = []
count: int = 1
for i in range(1, len(string)):
    if string[i-1] == string[i]:
        count += 1
    else:
        ans.append((string[i-1], count))
        count = 1

ans.append((string[-1], count))
print(ans)
