---
name: sdlc-definir
description: Analiza la necesidad y resuelve las dudas funcionales antes de preparar OpenSpec.
---

# Definir el cambio

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de definir.

Aplica la regla de uso obligatorio de `sdlc` a cualquier cambio. La valoración de tamaño o importancia permite ajustar el detalle de la ficha, pero omitir el flujo requiere autorización expresa para ese cambio y su registro previo en `.sdlc/`.

1. Lee la petición, las instrucciones, las especificaciones y el código pertinente. Prepara una ficha con objetivo, alcance y exclusiones, actores, reglas, datos, excepciones, escenarios y fuentes.
2. Contrasta cada duda con las fuentes. Registra las reglas confirmadas y su origen. Pregunta por las decisiones funcionales que las fuentes no resuelvan y que afecten al comportamiento o a la aceptación.
3. Agrupa las preguntas independientes. Ofrece opciones y una recomendación fundamentada cuando proceda; la opción recomendada termina en (recomendado) y aparece primero. Usa el selector interactivo de Codex según sdlc y admite texto libre desde el selector. Registra preguntas, motivo, opciones, recomendación y respuestas reales.
4. Incorpora las respuestas y revisa las dudas nuevas. Si no hay dudas, continúa a planificación sin pedir aprobación de la ficha. Conserva la ficha y las preguntas en .sdlc/changes/ID/refinement.json con version 4 cuando se cree el cambio.

Si se invoca esta fase directamente, aplica el inicio de fase de `sdlc`: anuncia la identidad con `phase-identity --phase definición` y, si abres una especificación nueva, consulta y muestra el aviso de cuota en el primer mensaje funcional según esa skill. Consulta la preferencia `design_patterns` del proyecto al definir el alcance arquitectónico. Si falta en un consumidor instalado, utiliza sync para recabarla antes de planificar el desarrollo.

Durante el análisis inicial, usa `sdlc-revisor` para el análisis habitual y `sdlc-analista-funcional` para reglas de negocio, compatibilidad del contrato o criterios de aceptación críticos. Si el trabajo requiere delegación y es un cambio nuevo, crea primero el borrador OpenSpec para disponer de un identificador con el que verificar la política y registrar la actividad. Aplica la alternativa de `sdlc` si la sesión carece del perfil.

## Versionado semántico

Aplica la regla de `sdlc`. En la ficha propone `major`, `minor` o `patch` y explica el efecto concreto para las personas e integraciones que usan el proyecto. Si alguien califica un cambio interno como grande, comprueba si cambia el contrato público. Pregunta por decisiones de compatibilidad que las fuentes dejen abiertas, con consecuencias y ejemplos de uso en lugar de pedir que la persona elija un número sin contexto.
