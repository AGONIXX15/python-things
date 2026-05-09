import random
import time
import os

# with open("algo.txt", "r") as f:
#     time_now: float = float(f.readline())


# random.seed(time_now)
# for i in range(10):
#     print(random.randint(0, 10))

a: int = 0b00000000


def save_number(number: int, index: int, number_to_save: int):
    shift: int = index*2
    number &= ~(0b11 << shift)
    number |= (number_to_save & 0b11) << shift
    return number


def get_number(number: int, index: int):
    shift: int = index * 2
    return (number >> shift) & 0b11


a = save_number(a, 0, 3)
a = save_number(a, 1, 1)
a = save_number(a, 2, 2)

print(get_number(a, 0), get_number(a, 1), get_number(a, 2))
