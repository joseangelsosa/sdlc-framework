# Diseño

## Contexto

Las skills dirigen la definición en conversación. OpenSpec conserva requisitos y tareas, pero la utilidad no comprueba decisiones funcionales antes de implementar.

## Decisiones

- Guardar la ficha funcional y las rondas en `.sdlc/changes/<id>/refinement.json`. Incluir objetivos, alcance, actores, reglas, datos, excepciones, escenarios y fuentes según corresponda. Cada pregunta tendrá identificador, motivo, opciones, recomendación fundamentada si procede, criticidad y respuesta humana o estado pendiente.
- Registrar la aprobación humana con responsable, expresión y huella de la ficha y los requisitos OpenSpec del cambio. Calcular la huella sobre contenido estable, excluyendo la propia aprobación y las tareas. Un cambio en esos contenidos invalida la aprobación.
- Añadir una comprobación local de refinamiento que informe decisiones críticas pendientes, registros incompletos y aprobaciones ausentes o caducadas. Las skills la ejecutarán antes de implementar y la revisión exigirá el resultado vigente. La persona responsable valida el contenido y la utilidad comprueba su consistencia local.
- Usar el modo de responsabilidad existente para identificar a quien aprueba. Las preguntas se agrupan cuando son independientes y admiten texto libre. Una respuesta nueva puede abrir otra ronda.

## Límites y riesgos

La utilidad no puede determinar por sí sola si falta una regla de negocio. La skill exige contrastar la ficha con las fuentes y los escenarios. Los registros locales presuponen un entorno de confianza. Los cambios ya archivados conservan su formato.

## Incorporación

Actualizar las skills y documentar el formato y el procedimiento. Los cambios activos que carezcan de registro deberán completar el refinamiento antes de implementar. Los hooks siguen desactivados.
