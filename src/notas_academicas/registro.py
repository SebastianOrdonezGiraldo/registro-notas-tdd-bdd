from dataclasses import dataclass
from numbers import Real


NOTA_MINIMA = 0.0
NOTA_MAXIMA = 5.0
NOTA_APROBACION = 3.0


class NotaInvalidaError(ValueError):
    pass


class NotaDuplicadaError(ValueError):
    pass


class NotaNoEncontradaError(LookupError):
    pass


class SinNotasRegistradasError(ValueError):
    pass


@dataclass(frozen=True)
class NotaAcademica:
    estudiante_id: str
    materia: str
    semestre: str
    valor: float

    @property
    def esta_aprobada(self) -> bool:
        return self.valor >= NOTA_APROBACION


class RegistroNotas:
    def __init__(self) -> None:
        self._notas: list[NotaAcademica] = []

    @property
    def notas(self) -> tuple[NotaAcademica, ...]:
        return tuple(self._notas)

    def registrar_nota(
        self, estudiante_id: str, materia: str, semestre: str, nota: Real
    ) -> NotaAcademica:
        if self._ya_existe_nota(estudiante_id, materia, semestre):
            raise NotaDuplicadaError(
                "ya existe una nota para esa materia en ese semestre"
            )

        valor = self._validar_nota(nota)
        nota_academica = NotaAcademica(estudiante_id, materia, semestre, valor)
        self._notas.append(nota_academica)
        return nota_academica

    def esta_aprobada(self, estudiante_id: str, materia: str, semestre: str) -> bool:
        return self._buscar_nota(estudiante_id, materia, semestre).esta_aprobada

    def notas_de_estudiante(self, estudiante_id: str) -> tuple[NotaAcademica, ...]:
        return tuple(nota for nota in self._notas if nota.estudiante_id == estudiante_id)

    def promedio_estudiante(self, estudiante_id: str) -> float:
        notas = self.notas_de_estudiante(estudiante_id)
        if not notas:
            raise SinNotasRegistradasError("El estudiante no tiene notas registradas")
        return sum(nota.valor for nota in notas) / len(notas)

    def _buscar_nota(
        self, estudiante_id: str, materia: str, semestre: str
    ) -> NotaAcademica:
        for nota in self._notas:
            if self._coincide_clave(nota, estudiante_id, materia, semestre):
                return nota
        raise NotaNoEncontradaError(
            "No existe una nota registrada para esa materia en ese semestre"
        )

    def _ya_existe_nota(self, estudiante_id: str, materia: str, semestre: str) -> bool:
        return any(
            self._coincide_clave(nota, estudiante_id, materia, semestre)
            for nota in self._notas
        )

    def _coincide_clave(
        self, nota: NotaAcademica, estudiante_id: str, materia: str, semestre: str
    ) -> bool:
        return (
            nota.estudiante_id == estudiante_id
            and nota.materia == materia
            and nota.semestre == semestre
        )

    def _validar_nota(self, nota: Real) -> float:
        if not isinstance(nota, Real):
            raise NotaInvalidaError("La nota debe ser numerica")
        if nota < NOTA_MINIMA or nota > NOTA_MAXIMA:
            raise NotaInvalidaError("La nota debe estar entre 0.0 y 5.0")
        return float(nota)
