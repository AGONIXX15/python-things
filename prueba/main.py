#        0  1  2  3  4  5  6


# key | value
# 0   |  ["sebastian", 22]
# append agregar
# lista.append("aadad")
# lista.append(1)
# lista.append(3.4)

# lista.remove(4)

# lista.pop(0)
# print(lista)

# for i in range(1, 4):
#     name = input(f"ingresa tu nombre {i}:")
#     age = int(input("ingresa tu edad: "))
#     lista.append([name, age])
# print(lista)

dct = {}


def ingresar_usuario(indice: int):
    name = input("ingrese el nombre del usuario:")
    age = input("ingrese la edad usuario:")
    dct[indice] = [name, age]



def eliminar_usuario():
    mostrar_usuarios()
    indice = int(input("ingrese algun usuario para eliminar:"))
    if indice not in dct:
        print("error ingresaste mal el indice")
    else:
        dct.pop(indice)


def mostrar_usuarios():
    for key, value in dct.items():
        print(f"{key}. nombre {value[0]}, edad {value[1]}")


def actualizar_usuario():
    mostrar_usuarios()
    indice = int(input("escoge algun usuario a actualizar:"))
    if indice not in dct:
        print("error ingresaste mal el indice")
        return
    nuevo_nombre = input("ingrese el nuevo nombre:")
    nueva_edad = int(input("ingrese la nueva edad:"))
    dct[indice][0] = nuevo_nombre
    dct[indice][1] = nueva_edad
    print("ha sido actualizado")


def menu():
    indice = 1
    while True:
        print("bienvenido al menu")
        print("ingrese una opcion:")
        print("1. ingresar un usuario")
        print("2. eliminar un usuario")
        print("3.mostrar usuarios")
        print("4. actualizar un usuario")
        print("5. salir...")
        opcion = int(input("ingrese una opcion: "))
        match opcion:
            case 1:
                ingresar_usuario(indice)
                indice += 1
            case 2:
                eliminar_usuario()
            case 3:
                mostrar_usuarios()
            case 4:
                actualizar_usuario()
            case 5:
                print("saliendo...")
                break
            case _:
                print("ingresaste la opcion mal")


menu()
