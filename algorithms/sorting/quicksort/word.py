
def palabra(word: str) -> list[str]:
    res: list[str] = [x for x in word]
    ans: list[str] = []
    for i in range(len(res)):
        if res[i] == " ": 
            continue
        res[i] = res[i].upper()
        ans.append("".join(res))
        res[i] = res[i].lower()
    return ans


print(palabra("hola mundo"))
