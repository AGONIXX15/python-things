from sys import stdin


n: int = int(stdin.readline())

for i in range(n):
    word: str = stdin.readline()[:-1]
    if len(word) > 10:
        res: list[str] = [word[0], str(len(word)-2), word[-1]]
        print("".join(res))
    else:
        print(word)
