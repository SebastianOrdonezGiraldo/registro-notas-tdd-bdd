import pytest

from notas_academicas.registro import (
    NotaDuplicadaError,
    NotaInvalidaError,
    RegistroNotas,
    SinNotasRegistradasError,
)


def test_cp_001_registrar_nota_valida_guarda_el_valor():
    registro = RegistroNotas()

    nota = registro.registrar_nota("E001", "PRU101", "2026-1", 4.2)

    assert nota.valor == 4.2


def test_cp_002_registrar_nota_menor_a_cero_lanza_error_claro():
    registro = RegistroNotas()

    with pytest.raises(NotaInvalidaError, match="entre 0.0 y 5.0"):
        registro.registrar_nota("E001", "PRU101", "2026-1", -0.1)


def test_cp_003_registrar_nota_en_limite_superior_es_valida():
    registro = RegistroNotas()

    nota = registro.registrar_nota("E001", "PRU101", "2026-1", 5.0)

    assert nota.valor == 5.0


def test_cp_004_registrar_nota_no_numerica_lanza_error_claro():
    registro = RegistroNotas()

    with pytest.raises(NotaInvalidaError, match="numerica"):
        registro.registrar_nota("E001", "PRU101", "2026-1", "cuatro")


def test_cp_005_nota_justo_debajo_de_tres_reprueba():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 2.9)

    aprobada = registro.esta_aprobada("E001", "PRU101", "2026-1")

    assert aprobada is False


def test_cp_006_nota_en_tres_cero_aprueba():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 3.0)

    aprobada = registro.esta_aprobada("E001", "PRU101", "2026-1")

    assert aprobada is True


def test_cp_007_nota_justo_encima_de_tres_aprueba():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 3.1)

    aprobada = registro.esta_aprobada("E001", "PRU101", "2026-1")

    assert aprobada is True


def test_cp_008_promedio_con_varias_notas_calcula_la_media():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 4.0)
    registro.registrar_nota("E001", "MAT101", "2026-1", 3.0)
    registro.registrar_nota("E001", "ING101", "2026-1", 2.0)

    promedio = registro.promedio_estudiante("E001")

    assert promedio == pytest.approx(3.0)


def test_cp_009_promedio_con_una_sola_nota_retorna_la_misma_nota():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 4.5)

    promedio = registro.promedio_estudiante("E001")

    assert promedio == pytest.approx(4.5)


def test_cp_010_promedio_sin_notas_lanza_error_claro():
    registro = RegistroNotas()

    with pytest.raises(SinNotasRegistradasError, match="no tiene notas"):
        registro.promedio_estudiante("E001")


def test_cp_011_registrar_primera_nota_de_materia_semestre_es_permitido():
    registro = RegistroNotas()

    registro.registrar_nota("E001", "PRU101", "2026-1", 4.0)

    assert len(registro.notas) == 1


def test_cp_012_registrar_misma_materia_mismo_semestre_lanza_error_claro():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 4.0)

    with pytest.raises(NotaDuplicadaError, match="ya existe una nota"):
        registro.registrar_nota("E001", "PRU101", "2026-1", 4.8)


def test_cp_013_registrar_misma_materia_en_semestre_diferente_es_permitido():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 4.0)

    registro.registrar_nota("E001", "PRU101", "2026-2", 4.8)

    assert len(registro.notas) == 2


def test_cp_014_registrar_misma_materia_semestre_para_otro_estudiante_es_permitido():
    registro = RegistroNotas()
    registro.registrar_nota("E001", "PRU101", "2026-1", 4.0)

    registro.registrar_nota("E002", "PRU101", "2026-1", 3.8)

    assert len(registro.notas) == 2
