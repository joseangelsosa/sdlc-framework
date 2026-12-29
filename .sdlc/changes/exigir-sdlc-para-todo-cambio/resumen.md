# Exigir SDLC para todo cambio

## Alcance e hito

La persona solicita que todo cambio siga el framework. Una excepción por tamaño o importancia requiere autorización expresa para el cambio concreto. Se actualizan instrucciones, documentación y cobertura de estas reglas. Sin commit, publicación ni despliegue.

## Decisiones y revisión funcional

Se mantiene la posibilidad de ajustar el detalle al alcance. La autorización de una excepción debe registrarse antes de omitir el flujo y no cubre cambios posteriores. La revisión funcional de los artefactos no encontró dudas.

## Correcciones

Se reservó un ciclo al fallar la comprobación de redacción de la skill de implementación. Se hizo explícito allí el registro de la autorización en .sdlc.

## Candidata para aceptación

Huella `68af1a9da62345ae317c6f2d3f8384afe0d71042d4d77e3040f1f0a6dcdd3cce`. OpenSpec estricto válido; revisión funcional y puerta SDLC vigentes. La comprobación `checks/5912712b-86d0-4def-a2e2-b4a254ad3c93.json` acredita 117 pruebas superadas sin omisiones.

La sesión principal revisó el diff y la matriz QA. Las pruebas verifican las instrucciones y su distribución; la conducta conversacional de un agente externo no se ejecutó. Se propone una versión menor por añadir una política explícita al flujo público.

Escenarios para aceptación:

- Un ajuste pequeño de código, documentación o configuración sigue OpenSpec y las fases SDLC.
- Una excepción propuesta requiere presentar alcance y motivo y esperar autorización expresa.
- La autorización se registra antes de omitir el flujo y solo cubre el cambio concreto.
- El silencio o una respuesta ambigua mantienen el flujo obligatorio.

La persona respondió «vale». Se registró la aceptación de esta candidata y se archivó OpenSpec en `openspec/changes/archive/2026-12-29-exigir-sdlc-para-todo-cambio`. No se realizó commit, publicación ni despliegue.
