---
name: sdlc-publicar
description: Prepara y ejecuta una publicación Git opcional después del cierre SDLC mediante autorización específica.
---

# Publicación Git

1. Actúa solo ante una petición explícita de publicación. Lee AGENTS.md, la configuración y el cierre del cambio indicado. La publicación del propio framework requiere autorización específica independiente.
2. Desde la raíz ejecuta `python3 tools/sdlc/publication.py plan --change ID --message "Mensaje"`. Si falta cierre, autenticación o hay conflictos, informa y detente.
3. Presenta destino, visibilidad, rama, archivos, exclusiones, acciones y huella del plan. Revisa con la persona los archivos y posibles secretos. Los detectores tienen límites.
4. Solicita autorización específica para los efectos del plan presentado. Tras recibirla ejecuta `python3 tools/sdlc/publication.py publish --change ID --message "Mensaje" --approve HUELLA`. Si cambia el plan, preséntalo de nuevo.
5. Informa del resultado y de la sincronización. Ante efectos inciertos inspecciona el diario local y concilia con la persona antes de repetir. No uses force push ni sustituyas remotos incompatibles.

## Autenticación y conexión

Tras la confirmación de publicar, comprueba la sesión con `python3 tools/sdlc/publication.py authenticate --confirm-publication`. Si falta, la utilidad ofrece iniciar sesión mediante gh en el navegador. Si la persona cancela o falla, conserva el proyecto local e informa del bloqueo. Si una operación requiere el conector GitHub de Codex y falta la conexión, indica a la persona que conecte GitHub desde la configuración de conexiones de Codex y espere a que termine. La sesión de gh y la conexión de Codex se verifican por separado. Nunca solicites tokens en el chat.

## Versión estable opcional

Pregunta si se desea una publicación ordinaria o una versión estable. La publicación ordinaria no crea tags. Para una versión estable, prepara el plan con `--stable` y, si hace falta, `--kind major|minor|patch`. Presenta la versión actual y propuesta. El responsable puede elegir otra versión válida con `--version vMAJOR.MINOR.PATCH`.

Si hay cambios sin commit, publica primero el código con su autorización y prepara después el plan estable sobre el SHA resultante. Solicita autorización para el plan estable concreto y usa las mismas opciones al ejecutar `publish`. Ante una colisión o un resultado incierto, detente y concilia el diario. Nunca muevas, elimines ni sobrescribas tags.
