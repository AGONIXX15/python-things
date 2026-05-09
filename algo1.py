
lista: list[list[int]] = [[25,12,26,7,15],
                          [12,12,2,9,25],
                          [25,6,4,25,6],
                          [1,4,6,10,9],
                          [2,25,8,5,8]]


dct: dict[int,int] = {}

total: int = 0
for row in lista:
    for value in row:
        if value not in dct:
            dct[value] = 1
        else:
            dct[value] += 1
        total += value


for key,value in dct.items():
    print(f"el numero {key} aparecio {value} de veces")

print(f"la suma total fue de {total}")



def init(self, name, age):
    self.name = name
    self.age = age

Persona = type(
    "Persona",
    (),
    {
        "__init__": init
    }

)

p = Persona("sebastian",16)
print()
