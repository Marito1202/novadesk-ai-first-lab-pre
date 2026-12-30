# Historias de usuario — backlog semilla

## HU-01 — Registrar una solicitud
Como agente de soporte quiero crear un ticket con título, descripción y prioridad para iniciar atención.
Criterios:
- POST `/tickets` retorna 201 e identificador.
- Una prioridad fuera de catálogo retorna 422.

## HU-02 — Consultar solicitudes
Como coordinador quiero listar tickets y filtrar por estado para priorizar trabajo.
Criterios:
- GET `/tickets` devuelve una lista de tickets.
- GET `/tickets?status=open` devuelve solo tickets abiertos.

## HU-03 — Controlar transiciones
Como agente de soporte quiero cambiar estados con reglas para preservar el proceso.
Criterios:
- No se permite `open -> resolved` directamente; retorna 409.
- Sí se permite `open -> in_progress -> resolved`.

## HU-04 — Verificar disponibilidad funcional
Como responsable operativo quiero usar `/health` para comprobar que la API responde.
Criterios:
- GET `/health` devuelve HTTP 200 y `status=ok`.

## HU-05 — Nueva funcionalidad para la práctica
Como coordinador quiero asignar un responsable a cada ticket para conocer quién lo atiende.
Criterios tentativos:
- Nuevo endpoint `PATCH /tickets/{id}/assignee`.
- Debe validar que el responsable no esté vacío.
- La respuesta devuelve el responsable actualizado.
- **Esta historia se desarrollará durante el curso**, no está implementada en el starter.
