---
name: sdlc-implementar
description: Genera código y pruebas para el hito autorizado de un cambio OpenSpec y comprueba su comportamiento.
---

# Implementar el hito

Antes de modificar código ejecuta `python3 tools/sdlc/sdlc.py refinement --change ID`. Si informa decisiones críticas pendientes o falta aprobación vigente, vuelve a definición o planificación según corresponda. Una respuesta nueva requiere actualizar la ficha y validar los requisitos afectados.

Diseña las pruebas desde la ficha aprobada, las decisiones críticas y los escenarios OpenSpec. Incluye casos positivos, negativos y excepciones pertinentes. Conserva los identificadores de las pruebas para la matriz de QA y comprueba sus aserciones.

1. Identifica el cambio, el hito y el alcance autorizado. Consulta sus requisitos, tareas y estado OpenSpec. Si la persona indicó continuar desde el hito presentado, registra esa decisión y procede.
2. Lee el código y las convenciones del proyecto. Relaciona cada tarea con sus requisitos y escenarios. Conserva los cambios ajenos.
3. Implementa el comportamiento necesario en los archivos pertinentes. Añade o actualiza pruebas que cubran los escenarios y los casos de error relevantes.
4. Ejecuta las comprobaciones configuradas en el proyecto mediante la utilidad del framework. Si aún no está disponible, utiliza los comandos de verificación documentados por el proyecto y conserva sus resultados.
5. Analiza los fallos atribuibles al cambio y corrígelos dentro del alcance. Consulta `.sdlc/project.json` para el presupuesto de corrección, con dos ciclos por defecto compartidos con la revisión posterior. Registra los ciclos consumidos en el resumen del cambio. Detente si se agota o si el fallo requiere cambiar requisitos.
6. Marca las tareas completadas en OpenSpec cuando exista evidencia. Presenta el diff, los resultados y los pendientes para revisión.

En comprobaciones de suites, verifica los resultados estructurados y las omisiones. Un código cero sin pruebas efectivas o con omisiones obligatorias no acredita el hito. Registra cualquier excepción opcional con su justificación en la configuración del proyecto.

Detén las operaciones fuera de alcance o sin permisos. Conserva los resultados de ejecuciones interrumpidas y comprueba sus efectos antes de repetirlas. Commit, push y despliegue requieren una instrucción específica.

Actualiza `.sdlc/changes/<id>/resumen.md` con los ciclos consumidos y las referencias a las comprobaciones y la candidata.

Vincula las tareas con sus escenarios y pruebas. Si los requisitos o el alcance cambian, presenta la decisión antes de modificar código. Ante un fallo atribuible y corregible, consulta `python3 tools/sdlc/sdlc.py cycles --change ID` y reserva un ciclo con `--reason MOTIVO` antes de corregir. Si devuelve código 1 o no se puede conciliar el registro, detén la corrección. Conserva la referencia a los registros de `corrections/` en el resumen.

Una comprobación interrumpida o con plazo agotado puede dejar un registro en `pending/`. Inspecciona sus efectos y solicita la decisión concreta de conciliación antes de repetirla. La utilidad conserva la conciliación y no ejecuta de nuevo el comando.
