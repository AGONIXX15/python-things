from dataclasses import dataclass

@dataclass
class Persona:
    name: str
    age: int


p = Persona("sebastian",16)

print(p)
