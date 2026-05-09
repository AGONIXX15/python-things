


class Persona:
    constante = 3
    def __init__(self, name: str = "Desconocido", age: int = 0):
        self.name = name
        self.age = age


    @classmethod
    def constructor_por_edad(cls, age: int):
        return cls(age=age)
        # return Persona(age=age)

    @classmethod 
    def constructor_por_nombre(cls, name: str):
        print("accedi a la constante")
        print(cls.constante)
        return cls(name=name)
        # return Persona(name=name)

    def saludo(self):
        print(f"mi nombre es {self.name} y mi edad es {self.age}")




