# Sesión 01 — Traspaso de requerimientos a GitHub Projects (3 h)

## Objetivo
Conectar especificación, Issues, tablero, ramas, commits y PR en una sola historia sin trabajar en local.

## Preconfiguración (instructor, antes de la clase)
- Tener una cuenta PERSONAL GitHub Free.
- Crear repo público `novadesk-ai-first-lab` habilitando Issues y Codespaces.
- Subir el starter por Codespaces web usando la guía del README.
- Verificar `pytest`, `/docs` y GitHub Actions.

## Minutaje (180 min)
| Minuto | Dinámica | Naturaleza | Evidencia |
|---|---|---|---|
| 00–10 | Reto inicial: ¿cómo demostrar que una HU está implementada? | Práctica | Respuestas |
| 10–25 | Teoría: relación SDD–Issue–commit–PR | Teoría | Modelo mental |
| 25–45 | Instructor demuestra abrir Codespace, tests, Swagger | Práctica | API y tests |
| 45–65 | Alumnos replican y crean repo | Práctica | Repo de cada alumno |
| 65–75 | Teoría: GitHub Projects, estados, permisos | Teoría | Criterios |
| 75–85 | Descanso | — | — |
| 85–110 | Crear 4 Issues y proyecto tipo Board | Práctica | Backlog visible |
| 110–135 | Asignar HU-05 a rama, realizar cambio guiado | Práctica | Commit con `Refs #N` |
| 135–144 | Teoría: PR como control de calidad + gobernanza | Teoría | Reglas |
| 144–171 | Abrir PR, validar Actions, actualizar tablero | Práctica | PR vinculado a Issue |
| 171–180 | Demo de estudiante, ticket de salida | Práctica | Link repositorio/PR |

> **34 min teoría + 136 min práctica + 10 min descanso**. Proporción 20/80 sobre 170 minutos efectivos; el descanso no se contabiliza como actividad pedagógica.

## Checklist de salida
- `GET /health` retorna 200.
- `GET /docs` muestra endpoints.
- `pytest` en Codespaces es satisfactorio.
- Proyecto GitHub Board contiene HU-01 a HU-05.
- Commit con referencia a Issue y PR asociado.
- Workflow CI se ejecuta y se registran resultados.

## Nota
No confundir el enlace escrito en un commit con sincronización autónoma del backlog. La automatización real (eventos, API, permisos y estado) se implementa y verifica en la sesión 02.
