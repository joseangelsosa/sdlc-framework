---
name: sdlc-implementar
description: Genera código y pruebas para el hito revisado funcionalmente.
---

# Implementar el hito

Antes de modificar código ejecuta python3 tools/sdlc/sdlc.py refinement --change ID --require-review. Si bloquea, vuelve a definición o planificación y resuelve las dudas antes de construir. Si cambian los artefactos, repite la revisión funcional.

1. Lee el código y relaciona las tareas con requisitos y escenarios. Conserva los cambios ajenos.
2. Implementa el comportamiento necesario y las pruebas de casos positivos, negativos y excepciones pertinentes.
3. Ejecuta las comprobaciones configuradas mediante la utilidad local. Verifica resultados estructurados y omisiones. Conserva las evidencias y vincula tareas con pruebas.
4. Ante fallos atribuibles, consulta cycles --change ID y reserva un ciclo con --reason antes de corregir. Detente si se agota el presupuesto o cambia el alcance.
5. Marca las tareas completadas con evidencia y presenta la candidata para revisión. Actualiza el resumen con las comprobaciones y ciclos. Commit, publicación y despliegue requieren instrucciones específicas. Inspecciona ejecuciones pendientes antes de repetirlas y registra su conciliación.
