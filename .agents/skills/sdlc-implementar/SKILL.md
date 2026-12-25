---
name: sdlc-implementar
description: Genera código y pruebas para el hito revisado funcionalmente.
---

# Implementar el hito

En los proyectos consumidores del framework, mantén las personalizaciones fuera de los componentes gestionados por sync, incluidos los archivos de las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y el registro `.sdlc/framework.lock.json` para identificar esos archivos. No los edites para adaptar el flujo a un proyecto concreto. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización. Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben realizarse en su repositorio de origen para distribuirlas mediante sync.

Antes de modificar código ejecuta python3 tools/sdlc/sdlc.py refinement --change ID --require-review. Si bloquea, vuelve a definición o planificación y resuelve las dudas antes de construir. Si cambian los artefactos, repite la revisión funcional.

1. Lee el código y relaciona las tareas con requisitos y escenarios. Conserva los cambios ajenos.
2. Implementa el comportamiento necesario y las pruebas de casos positivos, negativos y excepciones pertinentes.
3. Ejecuta las comprobaciones configuradas mediante la utilidad local. Verifica resultados estructurados y omisiones. Conserva las evidencias y vincula tareas con pruebas.
4. Ante fallos atribuibles, consulta cycles --change ID y reserva un ciclo con --reason antes de corregir. Detente si se agota el presupuesto o cambia el alcance.
5. Marca las tareas completadas con evidencia y presenta la candidata para revisión. Actualiza el resumen con las comprobaciones y ciclos. Commit, publicación y despliegue requieren instrucciones específicas. Inspecciona ejecuciones pendientes antes de repetirlas y registra su conciliación.

Aplica la decisión de `design_patterns` a cada hito. Con patrones habilitados, construye conforme a los patrones documentados por OpenSpec. Con patrones deshabilitados, sigue el diseño del cambio y las convenciones del proyecto sin introducir patrones como requisito general.

## Versionado semántico

Comprueba la compatibilidad acordada al construir y ejecutar las pruebas. Si aparece una incompatibilidad fuera del alcance previsto, vuelve a definición o planificación y actualiza la propuesta SemVer antes de continuar.
