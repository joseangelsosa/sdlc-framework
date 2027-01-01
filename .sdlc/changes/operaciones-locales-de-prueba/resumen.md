# Operaciones locales de prueba

## Alcance e hito

La persona autorizó con «continúa» actualizar la skill de entrada, README y escenarios OpenSpec. El hito termina con una candidata para aceptación. Se añadieron pruebas documentales de la guía. No se modificaron el motor Python ni los hooks. No se autorizó commit, publicación ni despliegue.

## Regla y versión

Los comandos existentes de arranque, parada, reinicio y pruebas locales pueden ejecutarse sin especificación si no modifican archivos del proyecto. Los temporales aislados externos o ignorados no deben alterar datos preexistentes. Los cambios persistentes, instaladores, infraestructura y flujos de despliegue siguen SDLC. Desplegar a producción sigue SDLC y requiere autorización específica. Ante efectos inciertos o potencialmente destructivos se aclara el alcance.

SemVer propuesto minor por ampliar de forma compatible la guía pública de uso.

## Revisión funcional y ciclos

La revisión funcional vigente no dejó dudas. Se consumieron dos ciclos de corrección. La escritura protegida de la skill requirió permiso del entorno. La revisión técnica y QA detectaron diferencias sobre producción, temporales y aserciones. Se alinearon los documentos y el delta, se ampliaron las pruebas y se repitió la suite sobre la candidata final. Una ejecución anterior se conserva como candidate_changed y no acredita esta candidata.

## Candidata para aceptación

Huella `6066b0a543b8f2339c6ebe272274e3074a0059aab5a6e316180dddf32ac6cabb`.

OpenSpec estricto válido. La comprobación `checks/a7a7eb7f-cc9c-4e2f-9b87-a371c84cfa63.json` acredita 146 pruebas superadas, sin omisiones. La puerta SDLC está lista. `qa-coverage.json` relaciona los cinco escenarios con las pruebas de la skill y el README. Estas pruebas verifican el contenido de las instrucciones, sin ejecutar una sesión real de Codex ni un despliegue.

Escenarios para aceptación

- Levantar el entorno local existente sin modificar el proyecto no abre OpenSpec.
- Parar, reiniciar y ejecutar pruebas locales permite temporales aislados sin alterar datos preexistentes.
- Un defecto que exige cambiar archivos del proyecto se comunica y sigue SDLC antes de corregirlo.
- Instaladores, infraestructura, flujos de despliegue y producción siguen SDLC, con autorización específica para desplegar a producción.
- Los efectos inciertos o potencialmente destructivos requieren aclarar el alcance antes de ejecutar.

## Cierre

La persona aceptó la candidata presentada con «sí». Se registró la aceptación y pasó la puerta de aceptación antes del archivo. OpenSpec integró el requisito en `openspec/specs/spec-workflow/spec.md` y archivó el cambio en `openspec/changes/archive/2027-01-01-operaciones-locales-de-prueba/`.

La especificación modificada pasa la validación estricta. La validación global detectó un aviso previo en el apartado Purpose de visor-skill, presente en HEAD. Se conserva sin modificar por quedar fuera del alcance.

La publicación opcional sugerida es GitHub, repositorio privado `sdlc-framework`, rama `main`. El estado permanece local hasta recibir autorización específica.
