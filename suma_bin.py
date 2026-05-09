"""
1
11
11
110
"""

string1: str = "00000011"
string2: str = "00000011"


def suma(string1: str, string2: str) -> str:

    curr_sum: int = 0
    carry: int = 0
    res: list[str] = []
    for i in reversed(range(8)):
        curr_sum = int(string1[i]) + int(string2[i]) + carry
        carry = curr_sum//2
        res.append(str(curr_sum % 2))

    if carry:
        res.append("1")
    return "".join(reversed(res))


print(suma(string1, string2))
