
numero: str = "130"
binario_numero = "0b10000010"

resultado: int = 0
for c in numero:
    resultado = resultado * 10 + int(c)
print(resultado)

resultado = 0
for c in binario_numero[2:]:
    resultado = resultado * 2 + int(c)

print(resultado)
