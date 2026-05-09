def romanToInt(s: str) -> int:
    dct: dict[str,int] = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
    }
    value: int = 0
    for i in range(len(s)-1):
        if dct[s[i]] < dct[s[i+1]]:
            value += -dct[s[i]]
        else:
            value += dct[s[i]]

    value += dct[s[len(s)-1]]
    return value

print(romanToInt("III"))
print(romanToInt("IV"))


def integer_to_roman(x: int) -> str:
    res: list[str] = []
    while x > 0:
        digit: int = x % 10
        if digit == 0: continue
    return ""
        




