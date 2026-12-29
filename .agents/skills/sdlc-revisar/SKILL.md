---
name: sdlc-revisar
description: Revisa una candidata contra los requisitos OpenSpec y los resultados de verificación técnica y funcional.
---

# Revisar el cambio

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de revisar.

Contrasta la ficha funcional y las decisiones con los escenarios implementados. El gate comprueba que la revisión funcional previa siga vigente.

Delega la revisión de la matriz de cobertura en `sdlc-qa` cuando el perfil esté disponible y coincida con la asignación del proyecto. Registra en `qa-coverage.json` las referencias de cada escenario y decisión crítica, y en `review.json` la huella de la matriz y las notas de revisión de la ficha. Comprueba que las aserciones cubran las reglas y excepciones. Si faltan escenarios o pruebas, registra un hallazgo bloqueante.

1. Identifica el cambio, el hito y la versión candidata. Ejecuta python3 tools/sdlc/sdlc.py ensure-checks --change ID para completar sin preguntar las comprobaciones configuradas que falten o estén antiguas. Si falla, revisa los resultados y resuelve el bloqueo antes de presentar la candidata. Lee los requisitos, el diff y los resultados.
2. Revisa la implementación por corrección, regresiones y riesgos técnicos. Deriva escenarios funcionales de los requisitos y contrástalos con la evidencia disponible.
3. Distingue pruebas escritas, ejecutadas y superadas. Cita archivos, escenarios y resultados. Registra los límites de la revisión.
4. Presenta hallazgos por prioridad. Si hay defectos bloqueantes corregibles dentro del alcance, vuelve a la implementación mientras quede presupuesto compartido.
5. Cuando la candidata cumpla los criterios, presenta a la persona el diff, las verificaciones y los escenarios de aceptación. Una indicación expresa de continuar desde esa presentación confirma la aceptación de esa versión.

Para suites, revisa los resultados estructurados, las omisiones y sus justificaciones. Si falta evidencia efectiva vigente, repite la comprobación correspondiente antes de ofrecer la candidata.

Usa `sdlc-revisor` para la revisión técnica delegada. Si el perfil requerido no está disponible, comunica la limitación y registra el agente que realiza la revisión conforme a la política de `sdlc`. La revisión no modifica código.

Registra los hallazgos, la candidata y las referencias a resultados en `.sdlc/changes/<id>/resumen.md`. Conserva cualquier bloqueo pendiente.

Consulta el mismo presupuesto mediante `python3 tools/sdlc/sdlc.py cycles --change ID`. Si un hallazgo requiere corrección, vuelve a implementación para reservar un ciclo antes de editar. Con presupuesto agotado, presenta el hallazgo pendiente.

Tras la revisión semántica, guarda `.sdlc/changes/<id>/review.json` con `candidate` igual a la huella actual y `findings` como lista. Cada hallazgo incluye `description`, `blocking` y `resolved`. Conserva también las referencias de evidencia en el resumen. Una lista vacía indica que la revisión realizada no encontró hallazgos. Ejecuta `python3 tools/sdlc/sdlc.py gate --change ID` antes de presentar la candidata.

Contrasta la candidata con `design_patterns` y el diseño OpenSpec. Verifica los patrones y la separación de responsabilidades cuando se hayan exigido. Con la opción deshabilitada, revisa el cumplimiento del diseño y los requisitos del cambio.

## Versionado semántico

Contrasta el nivel SemVer propuesto con los requisitos, el comportamiento previo y los resultados de las pruebas. Comprueba los usos existentes en cambios compatibles y la adaptación documentada en los incompatibles. Si el nivel cambia, corrige el resumen y explica su motivo antes de presentar la candidata.
