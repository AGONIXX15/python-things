import math


#a0 = 0
# a1 = 1
# an = an-1 + an-2
# r² = r + 1

# an = A*m1^n + B*m2^n
sqrt5 = math.sqrt(5)

m1 = (1 + sqrt5)/2
m2 = (1 - sqrt5)/2

A = 1/sqrt5
B = -A


n = int(input("numero de fibonacci a calcular: "))
result = A*(m1**n) + B*(m2**n)
print(int(result))
