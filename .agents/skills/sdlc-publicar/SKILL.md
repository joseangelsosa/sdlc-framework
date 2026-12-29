---
name: sdlc-publicar
description: Prepara y ejecuta una publicación Git opcional después del cierre SDLC mediante autorización específica.
---

# Publicación Git

Si esta es la primera skill SDLC de la tarea, ejecuta la comprobación de versión indicada en `sdlc` antes de preparar la publicación.

1. Actúa solo ante una petición explícita de publicación. Lee AGENTS.md, la configuración y el cierre del cambio indicado. La publicación del propio framework requiere autorización específica independiente.
2. Desde la raíz ejecuta `python3 tools/sdlc/publication.py plan --change ID --message "Mensaje"`. Si falta cierre, autenticación o hay conflictos, informa y detente.
3. Presenta destino, visibilidad, rama, archivos, exclusiones, acciones y huella del plan. Revisa con la persona los archivos y posibles secretos. Los detectores tienen límites.
4. Solicita autorización específica para los efectos del plan presentado. Tras recibirla ejecuta `python3 tools/sdlc/publication.py publish --change ID --message "Mensaje" --approve HUELLA`. Si cambia el plan, preséntalo de nuevo.
5. Informa del resultado y de la sincronización. Ante efectos inciertos inspecciona el diario local y concilia con la persona antes de repetir. No uses force push ni sustituyas remotos incompatibles.

## Autenticación y conexión

Tras la confirmación de publicar, comprueba la sesión con `python3 tools/sdlc/publication.py authenticate --confirm-publication`. Si falta, la utilidad ofrece iniciar sesión mediante gh en el navegador. Si la persona cancela o falla, conserva el proyecto local e informa del bloqueo. Si una operación requiere el conector GitHub de Codex y falta la conexión, indica a la persona que conecte GitHub desde la configuración de conexiones de Codex y espere a que termine. La sesión de gh y la conexión de Codex se verifican por separado. Nunca solicites tokens en el chat.

## Versión estable opcional

Si aún no está decidido, pregunta si se desea subir el código o publicar también una versión estable. Para una versión estable, revisa todos los cambios desde el último tag publicado y elige el nivel mayor requerido según la regla SemVer de `sdlc`. Usa los resúmenes de cierre y el impacto confirmado. Los mensajes de commit ayudan a buscar evidencia.

Presenta la versión actual y propuesta, el motivo en palabras sencillas y los pasos de adaptación que correspondan. Usa `--stable --kind major|minor|patch`. Si el impacto es incierto, explica qué está por decidir antes de proponer la versión. El responsable puede elegir otra versión válida con `--version vMAJOR.MINOR.PATCH`. Comprueba que comunica el impacto confirmado y vuelve a presentar el plan.

Si hay cambios sin commit, publica primero el código con su autorización y prepara después el plan estable sobre el SHA resultante. Solicita autorización para el plan estable concreto y usa las mismas opciones al ejecutar `publish`. Ante una colisión o un resultado incierto, detente y concilia el diario. Nunca muevas, elimines ni sobrescribas tags.
