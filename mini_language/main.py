

def operation(a: int, op: str, b:int):
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            if b != 0:
                return a / b
            print("error")
        case _:
            print("errorr operador desconocido")


regex = [
    (r"\d+", "numero"),
    (r"\d+.\d+", "flotante"),
    (r"\+", "suma"),
    (r"-", "resta"),
    (r"*", "multiplicacion"),
    (r"/", "division")
]


def tokenize(string: str):

