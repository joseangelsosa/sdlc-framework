# Cobertura funcional QA

## Alcance e hito
Usar la ficha aprobada para derivar pruebas, relacionar escenarios con resultados ejecutados y bloquear aceptación sin cobertura revisada. Hito en `openspec/changes/cobertura-funcional-qa/tasks.md`.

## Decisiones
La persona responsable autorizó «adelante» tras la presentación del alcance y los cuatro puntos del hito en esta conversación.

## Continuidad
Ciclos de corrección consumidos 0. La ficha y los requisitos se aprobaron con «adelante».

## Candidata y revisión

Candidata `6656fcedd94df8e0ecbc5c56af68ba8d5de87e6eeae5f9b3dac48bf9c060153d`. La suite `unit` superó 73 pruebas sin omisiones. Evidencia en `checks/5ddb4d0b-453c-4f21-a442-593400bae214.json`. OpenSpec pasó la validación estricta.

La matriz `qa-coverage.json` relaciona los seis escenarios con pruebas ejecutadas. `review.json` registra la revisión de la ficha y las aserciones. La aplicación semántica de las instrucciones QA requiere revisión en cada cambio.

## Cierre

La persona responsable aceptó la candidata con «sí, acepto». La aceptación consta en `acceptances/6656fcedd94df8e0ecbc5c56af68ba8d5de87e6eeae5f9b3dac48bf9c060153d.json`. El gate de aceptación pasó antes del archivo.

OpenSpec sincronizó `test-execution` y `review-and-close` y archivó el cambio en `openspec/changes/archive/2026-12-23-cobertura-funcional-qa/`. Las siete especificaciones pasaron la validación estricta.
