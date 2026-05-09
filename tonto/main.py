
city: str = input("de cual ciudad es: ")
age: int = int(input("ingrese la edad: "))
enrollment: int = int(input("valor de la matricula:"))

if city == "valledupar" and age < 18:
    print(f"{enrollment * 6/10}")
elif age < 18:
    print(f"{enrollment * 1/2}")
elif city == "valledupar" and age >= 18:
    print(f"{enrollment * 7/10}")
else:
    print(f"{enrollment * 9/10}")


