from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from notas_academicas.registro import RegistroNotas


FEATURE_FILE = Path(__file__).parent.parent / "features" / "registro_notas.feature"
scenarios(str(FEATURE_FILE))


@pytest.fixture
def contexto():
    return {}


@given("un registro de notas academicas disponible")
def registro_disponible(contexto):
    contexto["registro"] = RegistroNotas()


@given(
    parsers.parse(
        'el estudiante "{estudiante_id}" tiene registrada la nota {nota} '
        'en la materia "{materia}" durante "{semestre}"'
    )
)
def estudiante_tiene_nota(contexto, estudiante_id, nota, materia, semestre):
    contexto["registro"].registrar_nota(estudiante_id, materia, semestre, float(nota))


@when(
    parsers.parse(
        'consulto si el estudiante "{estudiante_id}" aprobo la materia "{materia}" '
        'en "{semestre}"'
    )
)
def consultar_aprobacion(contexto, estudiante_id, materia, semestre):
    contexto["resultado"] = contexto["registro"].esta_aprobada(
        estudiante_id, materia, semestre
    )


@when(parsers.parse('calculo el promedio del estudiante "{estudiante_id}"'))
def calcular_promedio(contexto, estudiante_id):
    try:
        contexto["promedio"] = contexto["registro"].promedio_estudiante(estudiante_id)
        contexto["error"] = None
    except Exception as error:
        contexto["error"] = error


@when(
    parsers.parse(
        'registro la nota {nota} para el estudiante "{estudiante_id}" '
        'en la materia "{materia}" durante "{semestre}"'
    )
)
def registrar_nota(contexto, nota, estudiante_id, materia, semestre):
    contexto["registro"].registrar_nota(estudiante_id, materia, semestre, float(nota))


@when(
    parsers.parse(
        'intento registrar otra nota de {nota} para el estudiante "{estudiante_id}" '
        'en la materia "{materia}" durante "{semestre}"'
    )
)
def intentar_registrar_otra_nota(contexto, nota, estudiante_id, materia, semestre):
    try:
        contexto["registro"].registrar_nota(
            estudiante_id, materia, semestre, float(nota)
        )
        contexto["error"] = None
    except Exception as error:
        contexto["error"] = error


@then(parsers.parse('el sistema debe indicar que el estudiante "{resultado}"'))
def verificar_resultado_aprobacion(contexto, resultado):
    esperado = resultado == "aprobo"
    assert contexto["resultado"] is esperado


@then(parsers.parse("el promedio calculado debe ser {promedio}"))
def verificar_promedio(contexto, promedio):
    assert contexto["promedio"] == pytest.approx(float(promedio))


@then(parsers.parse('el sistema debe informar que "{mensaje}"'))
def verificar_mensaje_error(contexto, mensaje):
    assert contexto["error"] is not None
    assert mensaje in str(contexto["error"])


@then(parsers.parse('el estudiante "{estudiante_id}" debe tener {cantidad:d} nota registrada'))
@then(
    parsers.parse(
        'el estudiante "{estudiante_id}" debe tener {cantidad:d} notas registradas'
    )
)
def verificar_cantidad_notas(contexto, estudiante_id, cantidad):
    notas = contexto["registro"].notas_de_estudiante(estudiante_id)
    assert len(notas) == cantidad
