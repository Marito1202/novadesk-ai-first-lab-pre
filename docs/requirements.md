# SDD mínimo — NovaDesk (caso didáctico sintético)

## Problema
Un equipo de soporte tecnológico necesita registrar, consultar y atender solicitudes sin perder trazabilidad entre requerimientos, código y tareas de trabajo.

## Alcance inicial
- Crear ticket con título, descripción y prioridad.
- Listar y consultar tickets.
- Actualizar estado mediante reglas de transición.
- Consultar `/health` y `/docs`.

## Reglas de negocio
- Prioridades válidas: `low`, `medium`, `high`.
- Estados válidos: `open`, `in_progress`, `resolved`.
- Transiciones: `open -> in_progress`; `in_progress -> open` o `resolved`.
- Un ticket resuelto no se reabre en el MVP; un cambio requiere una nueva HU.
- No hay usuarios ni control de acceso: **prototipo**, no producción.

## No funcionales / riesgos
- Repositorio público con datos sintéticos exclusivamente.
- No secretos en git. Sin SLA ni alta disponibilidad en el Codespace.
- La DB SQLite existe solo en el entorno temporal de laboratorio; no se garantiza la persistencia tras borrar el Codespace.
- CI debe demostrar que pruebas conocidas pasan; QA ampliado se implementará en el segundo curso.

## Cambios propuestos (no implementados inicialmente)
- Asignar responsable, registrar auditoría de transiciones.
- Dashboard de tickets por prioridad y antigüedad.
- Autenticación, políticas de acceso y observabilidad.
