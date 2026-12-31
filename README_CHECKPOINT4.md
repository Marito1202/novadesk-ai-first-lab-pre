# NovaDesk — Checkpoint 4 de Orquestación

Este paquete complementa el repositorio existente (NO lo reemplaza).

## Archivos a copiar en la raíz del repositorio

- `.github/workflows/issue-lifecycle.yml`: etiqueta Issues vinculadas a PR mientras se desarrollan y cuando se fusionan.
- `.github/workflows/backlog-report.yml`: genera un reporte a mano y también después de cada merge.
- `scripts/build_backlog_report.py`: consulta Issues y PR con GitHub CLI y produce Markdown.

## Preparación

1. Crear las dos etiquetas de Issues en GitHub > Issues > Labels:
   - `estado:en-desarrollo`
   - `estado:terminado`
2. Descomprimir este paquete en la raíz del repositorio desde Codespaces.
3. Crear una rama `feature/automatizar-backlog`; commitear los archivos y abrir PR tipo `chore: automatizar seguimiento del backlog` (no cierra HU-06).
4. Verificar el CI y fusionar el PR a `main`.
5. Para probar el etiquetado, editar el cuerpo del PR Draft de HU-06 con `Closes #10` (mantenerlo **sin fusionar**). Editarlo de nuevo para disparar el evento si ya existía.
6. Para generar el reporte, abrir GitHub > Actions > `NovaDesk - Reporte de backlog` > Run workflow; descargar el artefacto.

## Comportamiento y límites

- No ejecuta código de pull requests externos y no necesita PAT personal ni claves de IA.
- Actualiza **etiquetas de Issues**, no directamente el campo Status de GitHub Projects. El workflow nativo `Item closed -> Done` ya cubre el estado final del tablero.
- El reporte consulta las primeras 100 Issues y los 10 PR fusionados más recientes.
- El informe es determinista, no un resumen creado por LLM. La capa de IA se trabajará después.
- Dependencias de GitHub Actions: `checkout@v6` y `upload-artifact@v6`, compatibles con Node.js 24.
