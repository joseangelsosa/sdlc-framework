# Revisión funcional previa

## Alcance e hito
Implementar la revisión de los artefactos OpenSpec antes de construir y preguntar solo por dudas funcionales pendientes. Hito en `openspec/changes/revision-funcional-previa/tasks.md`.

## Decisiones
La persona solicitó revisar los ficheros generados y continuar sin preguntas cuando no haya dudas funcionales. Las dudas deben resolverse antes de construir. La persona pidió opciones seleccionables en Codex y texto libre para respuestas personalizadas.

## Continuidad
Ciclos de corrección: 1. Se corrigió la configuración de una fixture; registro en corrections/01.json. La validación estricta detectó nombres de escenarios omitidos; se conservaron los nombres vigentes en los deltas y la validación posterior pasó.

## Revisión y candidata
La revisión funcional previa consta en functional-review.json. Las skills indican el uso del selector interactivo de Codex y el aviso si no está disponible para una pregunta con opciones.

Candidata: b68fc5e4010b5e4ff3d5296aa886ae51b99f8fb54588e5ce8c6a524c6e7447af. Suite unit: 86 pruebas superadas, sin omisiones. Evidencia: checks/14c065f9-bbd2-4303-9169-b4e6fdb97d14.json. OpenSpec estricto válido. La matriz y revisión constan en qa-coverage.json y review.json. La interfaz interactiva de Codex no se ha probado con una pregunta real. Pendiente de aceptación humana.

## Cierre aceptado

Decisión humana: «sí acepto, haz además commit y push y subida de versión para actualizar en mi proyecto».

Candidata aceptada: `d6d40002b89ec92d090afbbfb2231f129124ef5b21fdee9205f837b39f2b4eb9`.

Archivo OpenSpec: `openspec/changes/archive/2026-12-23-revision-funcional-previa`.
