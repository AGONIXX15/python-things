
class Decorator:
    def executing(self, method_name: str, func):
        def wrapper(*args, **kwargs):
            print(f"[DEBUG] executing method \"{method_name}\"")
            return func(*args, **kwargs)
        return wrapper
    
    def __call__(self, cls: type):
        
        for key,value in cls.__dict__.items():
            if key.startswith("__"):
                continue

            if callable(value):
                setattr(cls,key,self.executing(key,value))

        return cls
        
@Decorator()
class Persona:
    def __init__(self,name: str) -> None:
        self.name = name

    def saludo(self):
        print(f"my name is {self.name}")


p = Persona("sebastian")
p.saludo()
