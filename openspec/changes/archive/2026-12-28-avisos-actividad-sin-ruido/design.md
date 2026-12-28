## Context

La identidad de fase devuelve un mensaje y campos técnicos. Las skills indican que se anuncie el estado sin verificar incluso cuando no hay nada que resolver.

## Decisions

El mensaje habitual identifica la fase y su estado en curso. Los campos de configuración y verificación siguen disponibles para herramientas y registros. Toda diferencia acreditada se comunica. Se compara con el modelo configurado y el solicitado cuando consten, y con la política si ambos faltan. La persona aceptó mostrar solo la fase en los avisos habituales, por lo que el modelo configurado queda en los datos técnicos. Las delegaciones mantienen el anuncio de agente, tarea y modelo solicitado o heredado. Se conserva el formato de los campos existentes.

## Migration

No se requiere migración de registros ni configuración. El texto del mensaje cambia para reducir avisos informativos.
