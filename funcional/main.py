class Matriculado:
    def __init__(self, matricula: bool = False):
        self.matricula: bool = matricula

    def matricular(self):
        self.matricula = True

    def matriculado(self) -> bool:
        return self.matricula

    def copy(self, matricula: bool = None):
        return Matriculado(
            self.matricula if matricula is None else matricula
        )

    def __str__(self):
        return "Matriculado" if self.matricula else "No matriculado"


matricula: Matriculado = Matriculado()
print(matricula)


matricula_no_falsa = matricula.copy(True)
print(matricula_no_falsa)
