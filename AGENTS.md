# Instrucciones del agente AI-First (referencia docente)

1. Leer `docs/requirements.md` y `docs/user_stories.md` antes de modificar la API.
2. Cambiar solo una historia de usuario por PR; citar `Refs #N`.
3. No inventar estado de tareas; consultar commits, PR y pruebas verificables.
4. Jamás publicar tokens, secretos ni datos reales; el repositorio es **público**.
5. No modificar el backlog automáticamente sin evidencia y autorización humana.
6. Mantener actualizados README, OpenAPI y pruebas cuando cambien endpoints.
7. Ejecutar `python -m pytest -q` y explicar errores antes de declarar listo.
8. Priorizar las APIs y permisos mínimos; nunca ejecución arbitraria de comandos de terceros.
9. No afirmar un despliegue permanente: Codespaces es un entorno de desarrollo temporal.
