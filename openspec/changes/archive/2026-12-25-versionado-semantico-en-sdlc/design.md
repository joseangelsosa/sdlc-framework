## Context

El framework ya calcula versiones estables `vX.Y.Z` a partir del último tag. Las skills necesitan el criterio de compatibilidad antes del momento de publicar.

## Decisions

- Definir el contrato público por lo que personas e integraciones pueden usar y esperar según lo publicado. Incluye flujos, formatos de datos, configuraciones y comandos cuando el proyecto los ofrece.
- Proponer major para una incompatibilidad, minor para funcionalidad compatible o aviso de retirada y patch para correcciones compatibles. En una publicación aplicar el mayor impacto desde el último tag, incluidos cambios cerrados pero todavía sin versionar.
- Documentar el impacto desde la ficha y en el diseño. Verificarlo en revisión, describir la migración si corresponde y conservar la clasificación en el resumen de cierre. Preguntar por decisiones de producto o compatibilidad que las fuentes no resuelvan. Si las fuentes bastan, explicar la propuesta.
- Explicar que `0.x.y` indica desarrollo inicial, `1.0.0` declara el contrato público estable y las versiones publicadas conservan su contenido. Adoptar la convención existente para primeras etiquetas de desarrollo.
- Mostrar versión anterior y propuesta con el efecto esperado para la persona. En sync, explicar el nivel según los tags y la compatibilidad según las notas disponibles. Mantener el cálculo del número y la autorización del tag en la utilidad de publicación.
