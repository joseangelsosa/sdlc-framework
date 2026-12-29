---
name: sdlc-implementar
description: Genera código y pruebas para el hito revisado funcionalmente.
---

# Implementar el hito

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de implementar.

Antes de construir cualquier cambio, aunque sea pequeño, comprueba que sigue el flujo SDLC. Omitirlo requiere autorización expresa para ese cambio, registrada en `.sdlc/`. Consulta la decisión y su alcance según `sdlc`.

En los proyectos consumidores del framework, mantén las personalizaciones fuera de los componentes gestionados por sync, incluidos los archivos de las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y el registro `.sdlc/framework.lock.json` para identificar esos archivos. No los edites para adaptar el flujo a un proyecto concreto. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización. Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben realizarse en su repositorio de origen para distribuirlas mediante sync.

Antes de modificar código ejecuta python3 tools/sdlc/sdlc.py refinement --change ID --require-review. Si bloquea, vuelve a definición o planificación y resuelve las dudas antes de construir. Si cambian los artefactos, repite la revisión funcional.

1. Lee el código y relaciona las tareas con requisitos y escenarios. Conserva los cambios ajenos.
2. Implementa el comportamiento necesario y las pruebas de casos positivos, negativos y excepciones pertinentes.
3. Ejecuta las comprobaciones configuradas mediante la utilidad local. Verifica resultados estructurados y omisiones. Conserva las evidencias y vincula tareas con pruebas.
4. Ante fallos atribuibles, consulta cycles --change ID y reserva un ciclo con --reason antes de corregir. Detente si se agota el presupuesto o cambia el alcance.
5. Marca las tareas completadas con evidencia y presenta la candidata para revisión. Actualiza el resumen con las comprobaciones y ciclos. Commit, publicación y despliegue requieren instrucciones específicas. Inspecciona ejecuciones pendientes antes de repetirlas y registra su conciliación.

Aplica la decisión de `design_patterns` a cada hito. Con patrones habilitados, construye conforme a los patrones documentados por OpenSpec. Con patrones deshabilitados, sigue el diseño del cambio y las convenciones del proyecto sin introducir patrones como requisito general.

## Capturas para revisión desde el móvil

Usa la última indicación inequívoca de la persona en el hilo. «Estoy desde el móvil» activa el modo móvil. «Estoy desde escritorio» lo desactiva en el mismo hilo. En un hilo sin indicación, las capturas quedan desactivadas. El equipo donde se ejecuta Codex y la conexión Remote quedan fuera de esta decisión.

- En modo móvil, cada vez que una vista o un estado con cambios visibles esté listo para probar, abre la interfaz en ejecución con las herramientas del proyecto o de la sesión. Toma una captura real de la vista o estado en condiciones aptas para compartir y muéstrala en el progreso del hilo en esa entrega. Si la vista cambia de forma visible en una entrega posterior, muestra una captura actualizada.
- Registra en el resumen del cambio el hito, la vista o el estado mostrado y la referencia disponible de la captura. Si guardas el archivo, usa un directorio ya ignorado por el proyecto o el destino de artefactos de la sesión.
- Con las capturas desactivadas, facilita la ruta o los pasos para probar cada entrega con cambios visibles. Omite las capturas en las entregas sin cambios visibles, incluso en modo móvil.
- Si no puedes capturar la interfaz o mostrar la imagen en el hilo, comunica y registra el motivo en esa entrega y facilita los pasos de revisión disponibles.

Las capturas complementan las comprobaciones configuradas y la aceptación humana de la candidata.

## Versionado semántico

Comprueba la compatibilidad acordada al construir y ejecutar las pruebas. Si aparece una incompatibilidad fuera del alcance previsto, vuelve a definición o planificación y actualiza la propuesta SemVer antes de continuar.
