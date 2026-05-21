from dataclasses import dataclass
from numbers import Real


class NotaInvalidaError(ValueError):
    pass


@dataclass(frozen=True)
class NotaAcademica:
    estudiante_id: str
    materia: str
    semestre: str
    valor: float


class RegistroNotas:
    def __init__(self):
        self.notas = []

    def registrar_nota(self, estudiante_id, materia, semestre, nota):
        if not isinstance(nota, Real):
            raise NotaInvalidaError("La nota debe ser numerica")
        if nota < 0.0 or nota > 5.0:
            raise NotaInvalidaError("La nota debe estar entre 0.0 y 5.0")

        nota_academica = NotaAcademica(estudiante_id, materia, semestre, float(nota))
        self.notas.append(nota_academica)
        return nota_academica
