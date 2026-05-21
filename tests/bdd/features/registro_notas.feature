Feature: Registro de notas academicas
  Como coordinador academico de la Universidad Regional del Sur
  quiero registrar y consultar notas de estudiantes
  para saber si aprueban sus materias, conocer su promedio y evitar registros duplicados.

  Background:
    Given un registro de notas academicas disponible

  @critical @smoke
  Scenario Outline: Determinar si un estudiante aprueba una materia
    Given el estudiante "E001" tiene registrada la nota <nota> en la materia "PRU101" durante "2026-1"
    When consulto si el estudiante "E001" aprobo la materia "PRU101" en "2026-1"
    Then el sistema debe indicar que el estudiante "<resultado>"

    Examples:
      | nota | resultado |
      | 2.9  | reprobo   |
      | 3.0  | aprobo    |
      | 3.1  | aprobo    |

  @smoke @regression
  Scenario: Calcular el promedio de un estudiante con varias notas
    Given el estudiante "E001" tiene registrada la nota 4.0 en la materia "PRU101" durante "2026-1"
    And el estudiante "E001" tiene registrada la nota 3.0 en la materia "MAT101" durante "2026-1"
    And el estudiante "E001" tiene registrada la nota 2.0 en la materia "ING101" durante "2026-1"
    When calculo el promedio del estudiante "E001"
    Then el promedio calculado debe ser 3.0

  @regression
  Scenario: Calcular el promedio de un estudiante con una sola nota
    Given el estudiante "E001" tiene registrada la nota 4.5 en la materia "PRU101" durante "2026-1"
    When calculo el promedio del estudiante "E001"
    Then el promedio calculado debe ser 4.5

  @critical
  Scenario: Informar error cuando un estudiante no tiene notas para promediar
    When calculo el promedio del estudiante "E001"
    Then el sistema debe informar que "no tiene notas registradas"

  @smoke
  Scenario: Registrar la primera nota de una materia en un semestre
    When registro la nota 4.0 para el estudiante "E001" en la materia "PRU101" durante "2026-1"
    Then el estudiante "E001" debe tener 1 nota registrada

  @critical @regression
  Scenario: Evitar una segunda nota en la misma materia y semestre
    Given el estudiante "E001" tiene registrada la nota 4.0 en la materia "PRU101" durante "2026-1"
    When intento registrar otra nota de 4.8 para el estudiante "E001" en la materia "PRU101" durante "2026-1"
    Then el sistema debe informar que "ya existe una nota"

  @regression
  Scenario: Permitir la misma materia en un semestre diferente
    Given el estudiante "E001" tiene registrada la nota 4.0 en la materia "PRU101" durante "2026-1"
    When registro la nota 4.8 para el estudiante "E001" en la materia "PRU101" durante "2026-2"
    Then el estudiante "E001" debe tener 2 notas registradas
