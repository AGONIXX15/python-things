

n = int(input("numero de la serie a calcular: "))

# an = an-1 + an-2
# a0 = 0
# a1 = 1
# r² = r + 1
# r² - r - 1 = 0
# (1 +|- sqrt(5))/2

# m1 = (1 + sqrt(5))/2
# m2 = (1 - sqrt(5))/2


# an = A * m1^n + B * m2^n
# 0 = A + B
# A = -B
# 1 = -B*(1 + sqrt(5))/2 + B(1 - sqrt(5))/2
# 1 = B(-1(1 + sqrt(5))/2 + (1 - sqrt(5))/2)
# 1 = 1/2 * B(-2sqrt(5))
# 1 = B(-sqrt(5))
# -1/sqrt(5) = B
# A = 1/sqrt(5)

sqrt5 = 5 ** 0.5
A = 1/sqrt5
B = -A

m1 = (1 + sqrt5)/2
m2 = (1 - sqrt5)/2

an = A*m1**n + B*m2**n

print(f"el resultado es: {an}")

