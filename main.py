


# def suma(*values) -> int:
#     total: int = 0
#     for value in values:
#         total += value
#     return total



# # print(suma(*[1,2,3,4,5,6]))

# def algo(**kwargs):
#     if "name" in kwargs:
#         print(kwargs["name"])
#     elif "age" in kwargs:
#         print(kwargs["age"])


# algo(**{"name": "sapo hp"})
# algo(name="sapo hp", age="15")

# x = 10 + 3

class Persona:
    def __init__(self,name:str, age:int) -> None:
        print("hola desde el constructor")
        self.name = name
        self.age = age
        self.iterable = [name, age]

    # def __new__(cls):
    #     instance = super().__new__(cls)
    #     print("hello world")
    #     return instance

    def __str__(self):
        return f"{self.name} {self.age}"

    
    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index == 2:
            raise StopIteration
        value = self.iterable[self.index]
        self.index += 1
        return value
        





p: Persona = Persona("hello world!", 16)
print(p)
