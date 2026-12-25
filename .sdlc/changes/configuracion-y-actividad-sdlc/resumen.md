# Configuración y actividad SDLC

## Alcance e hito

La persona solicita configurar patrones de diseño, decisiones del proyecto y modelos al instalar y durante sync, y mostrar agente y modelo desde el primer paso funcional. El hito cubre los dos bloques en las tareas OpenSpec y su comprobación aislada.

## Decisiones

Se conserva la política de modelos vigente como catálogo con recomendaciones. Los proyectos eligen modelos por perfil. El patrón concreto se determina en la planificación del cambio según la arquitectura del proyecto y sus requisitos. El caso del proyecto de pruebas sirve de contexto. Dos ciclos son la recomendación inicial y el proyecto puede elegir su presupuesto.

## Ciclos

Cero ciclos consumidos.

## Revisión funcional e implementación

OpenSpec validó los cuatro deltas en modo estricto. La revisión funcional quedó lista y confirmó el hito según la solicitud de incorporación. La preferencia de patrones forma parte de la huella de revisión. Si se activa, el cambio debe incluir la sección de patrones en el diseño. Las elecciones de modelos se aplican a los perfiles gestionados dentro de la política vigente y se revisan en cada sync.

Se consumió un ciclo para corregir la clasificación de una actualización detectada por la prueba de regresión de sync. Queda un ciclo del presupuesto actual.

## Candidata y aceptación

Candidata `faa84fcfc57ea277bb9d1aee48c5fe55e8580694cf37b507aee6ba5f308985af`. Comprobación `checks/5618b8a6-31ca-4f00-832d-d3dda32ec85b.json` con 100 pruebas ejecutadas y superadas. La puerta de revisión quedó lista. La matriz `qa-coverage.json` enlaza los 17 escenarios. La sincronización se verificó con una copia aislada de greeting y tags temporales, incluido el arranque por CLI.

La prueba de actividad acredita la identidad anterior a OpenSpec y el registro de modelos con evidencia sintética. En esta sesión Codex no expuso metadatos suficientes para identificar el modelo efectivo. Está pendiente la aceptación humana de la candidata antes de archivar.

## Cierre

La persona aceptó la candidata y solicitó publicar una versión estable para probarla en Video Studio. La aceptación quedó registrada mediante la puerta SDLC. OpenSpec archivó el cambio en `openspec/changes/archive/2026-12-25-configuracion-y-actividad-sdlc` y la validación estricta de las ocho especificaciones vigentes fue satisfactoria.
