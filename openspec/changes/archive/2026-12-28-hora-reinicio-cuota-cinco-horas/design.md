## Context

Codex devuelve ventanas con duración, porcentaje consumido y, cuando existe, `resetsAt` en segundos Unix. La sesión puede consultar la zona horaria local del usuario.

## Decisions

Usar la ventana de 300 minutos del bloque general de Codex. Convertir su marca Unix futura en segundos a fecha y hora locales del usuario, identificando la zona horaria. Rechazar tipos no numéricos, valores no finitos, fuera de rango o pasados. Si falta el porcentaje, indicar su ausencia y mostrar el reinicio válido. Mostrarla junto al porcentaje restante de 5 h. Si falta la marca o no se puede interpretar, conservar el porcentaje disponible y omitir la hora. Si la fecha local difiere de hoy, incluir la fecha. La ventana semanal conserva su formato. No guardar datos de cuenta en el proyecto.

## Migration

No se requiere adaptación. El aviso se mantiene opcional cuando el proveedor carece del dato.
