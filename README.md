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
