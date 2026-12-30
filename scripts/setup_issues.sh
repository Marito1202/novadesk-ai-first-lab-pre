#!/usr/bin/env bash
set -euo pipefail
# Ejecutar solo una vez dentro del repositorio GitHub desde Codespaces.
# Requiere `gh auth status` correcto y permisos para crear Issues.
for TITLE in \
  'HU-01 | Registrar una solicitud' \
  'HU-02 | Consultar solicitudes' \
  'HU-03 | Controlar transiciones de estado' \
  'HU-04 | Verificar disponibilidad funcional' \
  'HU-05 | Asignar responsable (nuevo requerimiento)'
do
  if gh issue list --state all --limit 100 --json title --jq '.[].title' | grep -Fxq "$TITLE"; then
    echo "EXISTE: $TITLE"
  else
    gh issue create --title "$TITLE" --body 'Consultar criterios de aceptación en docs/user_stories.md. Añadir pruebas y enlazar cambios mediante PR.'
  fi
done
