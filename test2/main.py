

class Persona:
    __slots__ = ["name","age"]
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def saludar(self):
        print(f"mi nombre es {self.name} y mi edad es {self.age}")


p: Persona = Persona("mike",18)
p.saludar()
