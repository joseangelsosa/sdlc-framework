---
name: sdlc-implementar
description: Genera código y pruebas para el hito autorizado de un cambio OpenSpec y comprueba su comportamiento.
---

# Implementar el hito

1. Identifica el cambio, el hito y el alcance autorizado. Consulta sus requisitos, tareas y estado OpenSpec. Si la persona indicó continuar desde el hito presentado, registra esa decisión y procede.
2. Lee el código y las convenciones del proyecto. Relaciona cada tarea con sus requisitos y escenarios. Conserva los cambios ajenos.
3. Implementa el comportamiento necesario en los archivos pertinentes. Añade o actualiza pruebas que cubran los escenarios y los casos de error relevantes.
4. Ejecuta las comprobaciones configuradas en el proyecto mediante la utilidad del framework. Si aún no está disponible, utiliza los comandos de verificación documentados por el proyecto y conserva sus resultados.
5. Analiza los fallos atribuibles al cambio y corrígelos dentro del alcance. Consulta `.sdlc/project.json` para el presupuesto de corrección, con dos ciclos por defecto compartidos con la revisión posterior. Registra los ciclos consumidos en el resumen del cambio. Detente si se agota o si el fallo requiere cambiar requisitos.
6. Marca las tareas completadas en OpenSpec cuando exista evidencia. Presenta el diff, los resultados y los pendientes para revisión.

Detén las operaciones fuera de alcance o sin permisos. Conserva los resultados de ejecuciones interrumpidas y comprueba sus efectos antes de repetirlas. Commit, push y despliegue requieren una instrucción específica.

Actualiza `.sdlc/changes/<id>/resumen.md` con los ciclos consumidos y las referencias a las comprobaciones y la candidata.
