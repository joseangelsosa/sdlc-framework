---
name: sdlc-planificar
description: Prepara un cambio OpenSpec a partir de un alcance aprobado y organiza tareas de implementación verificables.
---

# Planificar el cambio

Incluye tareas de prueba para los escenarios de la ficha y las decisiones críticas. Identifica los casos positivos, negativos y excepciones pertinentes para que QA pueda revisar su cobertura.

Conserva la ficha y las preguntas en `.sdlc/changes/<id>/refinement.json` con `version` 3. Conserva el texto visible de cada opción recomendada con el sufijo ` (recomendado)` y la misma recomendación en el registro. Contrasta los requisitos con la ficha. Ejecuta `python3 tools/sdlc/sdlc.py refinement --change ID` para obtener `presentation_fingerprint` y `fingerprint`. Presenta ficha, requisitos y hito. Registra una pregunta con `tipo` igual a `validacion`, opciones, recomendación, justificación, `presentacion` con la referencia al mensaje mostrado, `contenido` igual a `presentation_fingerprint` y `respuesta` literal de la persona. Tras la aprobación registra esa misma expresión con `refinement --change ID --approve "DECISIÓN" --fingerprint HUELLA --owner RESPONSABLE`, usando la huella actualizada. Si cambian ficha o requisitos, presenta de nuevo y registra otra validación.

1. Identifica el alcance aprobado y el cambio OpenSpec correspondiente. Consulta las especificaciones vigentes y el estado del cambio. Conserva los cambios ajenos.
2. Si hace falta un cambio nuevo, créalo mediante la CLI de OpenSpec disponible en el proyecto. Consulta la ayuda local cuando varíe la sintaxis. Si OpenSpec no está disponible, informa del bloqueo sin instalar herramientas.
3. Usa las instrucciones de artefactos de OpenSpec para preparar proposal, deltas de requisitos, diseño cuando proceda y tasks. Vincula cada requisito a escenarios observables.
4. Divide la implementación en tareas pequeñas. Incluye las pruebas y comprobaciones pertinentes al proyecto. Cada tarea debe tener un resultado identificable.
5. Ejecuta la validación estructural de OpenSpec para el cambio. Corrige los errores de los artefactos dentro del alcance aprobado. Registra el resultado real y sus límites.
6. Presenta el plan, el hito y las verificaciones previstas. Registra la indicación expresa de continuar cuando se refiera al hito presentado.

El plan deja el cambio preparado para sdlc-implementar cuando la persona autorice el hito presentado.

Registra el alcance aprobado, la referencia de la decisión y el hito en `.sdlc/changes/<id>/resumen.md`. Añade el resultado de la validación y la decisión sobre el hito cuando se produzca.

En cada tarea indica los requisitos o escenarios OpenSpec que cubre y cómo se verificará su resultado. Si un escenario carece de tarea, completa el plan antes de presentarlo.
