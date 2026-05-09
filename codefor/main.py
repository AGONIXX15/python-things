import math

def iter_divisors(n):
    divisors = []
    sqrt_n = int(math.sqrt(n))
    print(sqrt_n)
    for i in range(1, sqrt_n + 1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n // i)
    return sorted(divisors)

# Usage
n = 36
for d in iter_divisors(n):
    print(d, end=" ")
# Output: 1 2 3 4 6 9 12 18 36   
