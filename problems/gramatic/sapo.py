

tabla_transicion = {
    2: {'a': 1, 'b': 2},
    0: {'a': 1, 'b': 0},
    1: {'a': 0, 'b': 1},
}

message = {
    2: "no ingresaste ninguna 'a'",
    1: "cantidad impar de 'a' ingresadas",
    0: "cantidad par de 'a'(valido)",
}


print("verificar cantidad pares de a")
string: str = input("ingresa una cadena de a | b posibles: ")

state: int = 2
for c in string:
    state = tabla_transicion[state][c]

print(message[state])
