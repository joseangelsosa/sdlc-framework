---
name: sdlc-planificar
description: Prepara y revisa los artefactos OpenSpec antes de construir.
---

# Planificar el cambio

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de planificar.

1. Identifica el cambio pertinente y consulta OpenSpec. Crea el cambio mediante la CLI si hace falta. Prepara proposal, design, deltas de requisitos y tasks vinculadas a escenarios observables y verificaciones.
2. Ejecuta la validación estructural de OpenSpec y corrige los errores. Conserva la ficha y las preguntas en .sdlc/changes/ID/refinement.json con version 4.
3. Usa sdlc-revisar-funcional para realizar una segunda lectura funcional de proposal, design, specs y tasks frente a la petición, ficha y fuentes. Comprueba alcance, reglas, escenarios, excepciones y coherencia. Busca contradicciones, omisiones y decisiones de negocio implícitas. Registra evidencia concreta por dimensión.
4. Si hay dudas funcionales, regístralas como preguntas pendientes y preséntalas mediante el selector interactivo de Codex según sdlc, con opciones fundamentadas y respuesta libre. No construyas mientras estén pendientes. Incorpora las respuestas, actualiza los artefactos y repite la lectura.
5. Ejecuta python3 tools/sdlc/sdlc.py refinement --change ID --require-review para obtener review_fingerprint. Guarda .sdlc/changes/ID/functional-review.json con huella igual a review_fingerprint, revisor, resultado (sin_dudas o con_dudas), dudas (lista de identificadores) y evidencias (textos para alcance, reglas, escenarios, excepciones y coherencia). Solo usa sin_dudas tras completar la revisión y resolver todas las dudas.
6. Repite la comprobación. Si queda lista, registra el hito y continúa a implementación sin pedir aprobación adicional. Actualiza el resumen del cambio con la revisión y sus referencias.

Consulta `design_patterns` del proyecto. Si está activado, incluye una sección `## Patrones de diseño` en el diseño OpenSpec. Registra los patrones aplicables, las responsabilidades separadas y cómo comprobar su cumplimiento. Si el cambio prescinde de decisiones arquitectónicas, deja constancia del motivo. Si está desactivado, conserva la arquitectura existente y plantea el cambio sin una exigencia general de patrones. Si un requisito vigente obliga a usar un patrón y la preferencia plantea una discrepancia funcional, resuélvela antes de implementar.

## Versionado semántico

Registra en OpenSpec el nivel SemVer propuesto y el compromiso afectado. Incluye tareas y escenarios para comprobar que los usos existentes siguen funcionando o, si cambian de forma incompatible, cómo se actualizan los datos, configuraciones y flujos afectados. Contrasta esa evidencia durante la revisión funcional previa.
