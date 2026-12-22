---
name: sdlc-revisar
description: Revisa una candidata contra los requisitos OpenSpec y los resultados de verificación técnica y funcional.
---

# Revisar el cambio

1. Identifica el cambio, el hito y la versión candidata. Lee los requisitos, el diff y los resultados de comprobación.
2. Revisa la implementación por corrección, regresiones y riesgos técnicos. Deriva escenarios funcionales de los requisitos y contrástalos con la evidencia disponible.
3. Distingue pruebas escritas, ejecutadas y superadas. Cita archivos, escenarios y resultados. Registra los límites de la revisión.
4. Presenta hallazgos por prioridad. Si hay defectos bloqueantes corregibles dentro del alcance, vuelve a la implementación mientras quede presupuesto compartido.
5. Cuando la candidata cumpla los criterios, presenta a la persona el diff, las verificaciones y los escenarios de aceptación. Una indicación expresa de continuar desde esa presentación confirma la aceptación de esa versión.

La sesión principal puede realizar esta revisión. Cuando el proyecto solicite una segunda lectura, delega en un agente especializado disponible y registra quién revisó. La revisión no modifica código.

Registra los hallazgos, la candidata y las referencias a resultados en `.sdlc/changes/<id>/resumen.md`. Conserva cualquier bloqueo pendiente.
