# Registro de notas academicas

Proyecto del pre parcial de Pruebas de Software para construir un modulo de registro de notas academicas aplicando analisis de pruebas, TDD, BDD con Gherkin y pipeline CI/CD.

## Tecnologia elegida

Se usara Python con pytest, pytest-bdd y pytest-cov. La eleccion se debe a que permite escribir pruebas unitarias claras para el ciclo TDD, escenarios BDD legibles en Gherkin y reportes de cobertura faciles de integrar en GitHub Actions.

## Parte 1: Analisis de pruebas

### 1.1 Particiones de equivalencia para la nota

| Particion | Rango o condicion que cubre | Valor representativo | Resultado esperado |
|---|---:|---:|---|
| Nota menor al minimo permitido | nota < 0.0 | -0.1 | Rechazar la nota con error claro |
| Nota valida en el rango permitido | 0.0 <= nota <= 5.0 | 4.2 | Registrar la nota |
| Nota mayor al maximo permitido | nota > 5.0 | 5.1 | Rechazar la nota con error claro |
| Valor no numerico | No se puede comparar con el rango | "cuatro" | Rechazar el valor con error claro |

El requerimiento habla de una nota entre 0.0 y 5.0. Se asume que los limites son inclusivos porque el enunciado dice "entre" y luego define la aprobacion con una comparacion inclusiva en 3.0. Si el Product Owner quisiera excluir 0.0 o 5.0, los casos de borde cambiarian.

### 1.2 Analisis de valores limite para la nota

| Borde evaluado | Valor | Dentro del rango | Resultado esperado |
|---|---:|---|---|
| Justo antes del limite inferior | -0.1 | No | Rechazar la nota con error claro |
| Limite inferior exacto | 0.0 | Si | Registrar la nota |
| Justo despues del limite inferior | 0.1 | Si | Registrar la nota |
| Justo antes del limite superior | 4.9 | Si | Registrar la nota |
| Limite superior exacto | 5.0 | Si | Registrar la nota |
| Justo despues del limite superior | 5.1 | No | Rechazar la nota con error claro |

### 1.3 Preguntas al Product Owner sobre notas duplicadas

1. La restriccion de duplicado aplica por estudiante, materia y semestre, o solo por materia y semestre en todo el sistema? Esto cambia la clave de unicidad: si es por estudiante, dos estudiantes distintos pueden tener nota en la misma materia y semestre; si no, el sistema bloquearia registros validos de otros estudiantes.

2. Que campos identifican de forma oficial una materia y un semestre? Esto impacta las pruebas porque no es igual comparar por nombre escrito libremente que por codigo de materia y periodo academico normalizado; con texto libre aparecerian casos como "Pruebas de Software" versus "pruebas de software".

3. Si un estudiante necesita corregir una nota ya registrada, el sistema debe permitir actualizacion o debe rechazar siempre el segundo registro? Esto afecta el resultado esperado del camino de error y evita confundir una correccion autorizada con un duplicado invalido.

## Parte 2: Diseno formal de casos de prueba

Para estos casos se toma una decision explicita: el duplicado se valida por estudiante, materia y semestre. Tambien se decide que calcular promedio sin notas debe lanzar un error claro, porque no existe un promedio matematico sin datos.

| ID | Requerimiento | Descripcion | Precondicion | Datos de entrada | Pasos | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|---|
| CP-001 | R1: nota entre 0.0 y 5.0 | Registrar una nota valida dentro del rango | El estudiante no tiene nota previa para esa materia y semestre | estudiante: E001; materia: PRU101; semestre: 2026-1; nota: 4.2 | 1. Crear registro de notas. 2. Registrar la nota. | La nota queda registrada con valor 4.2 | Positivo |
| CP-002 | R1: nota entre 0.0 y 5.0 | Rechazar una nota menor al minimo permitido | El estudiante no tiene nota previa para esa materia y semestre | estudiante: E001; materia: PRU101; semestre: 2026-1; nota: -0.1 | 1. Crear registro de notas. 2. Intentar registrar la nota. | El sistema rechaza la nota e informa que debe estar entre 0.0 y 5.0 | Negativo |
| CP-003 | R1: nota entre 0.0 y 5.0 | Aceptar el limite superior exacto | El estudiante no tiene nota previa para esa materia y semestre | estudiante: E001; materia: PRU101; semestre: 2026-1; nota: 5.0 | 1. Crear registro de notas. 2. Registrar la nota. | La nota queda registrada con valor 5.0 | Borde |
| CP-004 | R1: nota entre 0.0 y 5.0 | Rechazar un valor no numerico como nota | El estudiante no tiene nota previa para esa materia y semestre | estudiante: E001; materia: PRU101; semestre: 2026-1; nota: "cuatro" | 1. Crear registro de notas. 2. Intentar registrar la nota. | El sistema rechaza el valor e informa que la nota debe ser numerica | Negativo |
| CP-005 | R2: aprobar con nota mayor o igual a 3.0 | Determinar reprobacion justo debajo del limite | Existe una nota registrada de 2.9 | nota: 2.9 | 1. Consultar si la materia esta aprobada. | El sistema indica que la materia esta reprobada | Borde |
| CP-006 | R2: aprobar con nota mayor o igual a 3.0 | Determinar aprobacion en el limite exacto | Existe una nota registrada de 3.0 | nota: 3.0 | 1. Consultar si la materia esta aprobada. | El sistema indica que la materia esta aprobada | Borde |
| CP-007 | R2: aprobar con nota mayor o igual a 3.0 | Determinar aprobacion justo encima del limite | Existe una nota registrada de 3.1 | nota: 3.1 | 1. Consultar si la materia esta aprobada. | El sistema indica que la materia esta aprobada | Borde |
| CP-008 | R3: calcular promedio | Calcular promedio con varias notas | El estudiante tiene tres notas registradas | notas: 4.0, 3.0, 2.0 | 1. Registrar las tres notas. 2. Calcular el promedio del estudiante. | El promedio calculado es 3.0 | Positivo |
| CP-009 | R3: calcular promedio | Calcular promedio con una sola nota | El estudiante tiene una nota registrada | nota: 4.5 | 1. Registrar la nota. 2. Calcular el promedio del estudiante. | El promedio calculado es 4.5 | Positivo |
| CP-010 | R3: calcular promedio | Rechazar promedio cuando el estudiante no tiene notas | El estudiante no tiene notas registradas | estudiante: E001 | 1. Crear registro de notas. 2. Calcular el promedio del estudiante. | El sistema informa que no hay notas registradas para calcular promedio | Negativo |
| CP-011 | R4: no duplicar nota | Registrar la primera nota de una materia en un semestre | El estudiante no tiene nota previa para esa materia y semestre | estudiante: E001; materia: PRU101; semestre: 2026-1; nota: 4.0 | 1. Crear registro de notas. 2. Registrar la nota. | La nota queda registrada correctamente | Positivo |
| CP-012 | R4: no duplicar nota | Rechazar segunda nota para la misma materia en el mismo semestre | Ya existe una nota de E001 en PRU101 durante 2026-1 | estudiante: E001; materia: PRU101; semestre: 2026-1; nota nueva: 4.8 | 1. Registrar una nota inicial. 2. Intentar registrar otra nota con la misma materia y semestre. | El sistema rechaza el registro e informa que ya existe una nota para esa materia en ese semestre | Negativo |
| CP-013 | R4: no duplicar nota | Permitir la misma materia en un semestre diferente | Ya existe una nota de E001 en PRU101 durante 2026-1 | estudiante: E001; materia: PRU101; semestre: 2026-2; nota nueva: 4.8 | 1. Registrar una nota en 2026-1. 2. Registrar otra nota de la misma materia en 2026-2. | La segunda nota queda registrada correctamente | Positivo |
| CP-014 | R4: no duplicar nota | Permitir la misma materia y semestre para otro estudiante | Ya existe una nota de E001 en PRU101 durante 2026-1 | estudiante nuevo: E002; materia: PRU101; semestre: 2026-1; nota nueva: 3.8 | 1. Registrar una nota para E001. 2. Registrar la misma materia y semestre para E002. | La nota de E002 queda registrada correctamente | Positivo |

## Estructura del repositorio

```text
src/notas_academicas/registro.py          Codigo de produccion
tests/unit/test_registro_notas.py         Tests unitarios TDD
tests/bdd/features/registro_notas.feature Escenarios Gherkin
tests/bdd/steps/test_registro_notas_steps.py Step definitions BDD
.github/workflows/ci.yml                  Pipeline de GitHub Actions
```

## Ejecucion local

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m pytest --cov=notas_academicas --cov-report=term-missing --cov-fail-under=80
```

## Pipeline CI/CD

El workflow de GitHub Actions se ejecuta en cada push o pull request hacia `main`. El pipeline instala dependencias, ejecuta pruebas unitarias y BDD en una sola corrida, genera reporte de cobertura y falla si la cobertura total baja de 80%.

## Reporte de cobertura

```text
Name                               Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------------------------------
src\notas_academicas\registro.py      59      1     12      2    96%   75->74, 77
------------------------------------------------------------------------------
TOTAL                                 59      1     12      2    96%

Required test coverage of 80% reached. Total coverage: 95.77%
23 passed, 13 warnings
```

## Parte 6: Reflexion

Disenar los casos de prueba antes de programar obligo a separar el problema de la solucion. En vez de empezar pensando en clases o funciones, primero quedaron claros los rangos validos, los errores esperados, los bordes y las reglas de negocio ambiguas. Eso redujo el riesgo de escribir codigo que "funciona" para el caso feliz pero no responde a lo que realmente debe validar un tester.

Lo mas dificil de seguir TDD fue respetar la fase RED sin adelantar implementacion. La tentacion de saltarse pasos aparecio especialmente en la regla de duplicados, porque era facil imaginar la solucion completa antes de escribir la prueba. Hacer commits separados ayudo a dejar evidencia del proceso y a detectar detalles concretos, como el mensaje exacto del error de duplicado.
