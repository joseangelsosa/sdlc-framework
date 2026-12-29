---
name: sdlc-revisar-funcional
description: Revisa los artefactos OpenSpec antes de construir y detecta dudas funcionales pendientes.
---

# Revisor funcional

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de revisar.

Selecciona el perfil según la política de `sdlc`. Delega el análisis de decisiones sobre reglas de negocio, compatibilidad del contrato o criterios de aceptación críticos en `sdlc-analista-funcional`. Usa `sdlc-revisor` para el análisis habitual. La sesión principal contrasta los resultados y conserva la revisión y las decisiones de la persona.

1. Lee la petición original, la ficha, las fuentes y los artefactos proposal, design, specs y tasks. Realiza una lectura funcional completa antes de implementar.
2. Contrasta alcance y exclusiones, reglas y datos, escenarios observables, excepciones y coherencia entre artefactos. Identifica contradicciones, omisiones y decisiones implícitas. Consulta las fuentes antes de preguntar.
3. Si una duda funcional sigue abierta, registra la pregunta y su efecto. Solicita respuesta mediante el selector interactivo de Codex según sdlc, con opciones fundamentadas y texto libre. Incorpora la respuesta, actualiza OpenSpec y repite la revisión de los artefactos afectados antes de construir.
4. Si no quedan dudas, registra en functional-review.json la huella vigente, el revisor, resultado sin_dudas, dudas vacías y evidencias concretas para alcance, reglas, escenarios, excepciones y coherencia. Obtén review_fingerprint con refinement --change ID --require-review. Ejecuta de nuevo la comprobación y permite avanzar si está lista.
5. Conserva la revisión en .sdlc/changes/ID/functional-review.json y referencia el resultado en el resumen. Una modificación funcional exige otra lectura. La sesión principal puede asumir el rol de revisor funcional.
