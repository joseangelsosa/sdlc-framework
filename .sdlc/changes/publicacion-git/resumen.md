# Publicación Git

## Alcance e hito

Solicitud explícita de definición y planificación de `publicacion-git`. Fase opcional posterior al cierre, configuración reproducible, plan revisable, autorización específica y adaptador GitHub. Sin publicación real del framework.

Hito autorizado para implementar las tareas de OpenSpec, ejecutar pruebas simuladas y comprobaciones locales.

## Decisiones

El responsable del proyecto indicó «autorizo. continúa» para el hito de implementación presentado. La petición anterior autorizó definición y plan. Commit, push y creación remota del framework requieren instrucciones específicas independientes.

## Ciclos

Cero ciclos consumidos.

## Candidata y comprobaciones

Artefactos en `openspec/changes/publicacion-git/`. Validación estructural registrada a continuación.

OpenSpec `validate publicacion-git --strict` válido. Estado 4/4 artefactos completos. Comprobación local de planificación mediante `python3 -B -m unittest discover -s tools/sdlc/tests -v`, 16 pruebas superadas. No acredita todavía el comportamiento de publicación ni constituye aceptación de una candidata de implementación.

## Implementación

Hito completado. Skill opcional, configuración, coordinador Git, adaptador GitHub, documentación y pruebas incorporados. OpenSpec estricto válido. La comprobación `unit` pasó 28 pruebas. Registro `checks/ea25acc0-ff65-4fbf-8c42-fc522e84bee9.json`. Candidata `5e9328f77799a886923b03ddf14437e6c6453bc67f1f786f4f7155fb5778004b`.

Los escenarios cubren selección y exclusiones, normalización, cierre y autorización, remoto incompatible, divergencia, autenticación, sincronización y conciliación. Se usaron repositorios Git temporales y GitHub simulado. No se realizó publicación real.

## Siguiente paso

Revisión de la candidata y presentación de escenarios para aceptación humana antes del archivo. Cero ciclos de corrección consumidos.

## Ajuste solicitado en revisión

El responsable pidió sugerir la publicación tras el cierre, conservar el repositorio local sin confirmación y guiar la autenticación y conexión con Codex cuando proceda. Se actualizaron requisitos, skills, utilidad y documentación. La sugerencia es local. La publicación exige autorización del plan concreto. La conexión del conector de Codex requiere completar su autorización en la interfaz.

Nueva candidata `1bdce03456d901e1a484614c7f43074b38070676ad8ca1c8c1458da1bc612482`. Comprobación `checks/91c4a953-ea13-45d8-920e-492406027acd.json` superada con 30 pruebas. El inicio de sesión se probó mediante simulación. Pendiente de revisión y aceptación de esta candidata. Cero ciclos de corrección consumidos.

## Ampliación funcional solicitada

El responsable solicitó incorporar versionado semántico nativo de Git antes de aceptar y cerrar. La decisión autoriza actualizar requisitos, diseño, tareas y criterios de aceptación. La implementación de la ampliación queda pendiente de autorización tras presentar este alcance.

Se conserva el historial de candidatas y comprobaciones anteriores. La última candidata histórica es `1bdce03456d901e1a484614c7f43074b38070676ad8ca1c8c1458da1bc612482`, con su registro de 30 pruebas. No acredita la ampliación.

OpenSpec estricto válido con 4/4 artefactos completos. Se añadieron tareas 6 y 7 pendientes. La ampliación funcional no consume ciclos de corrección. FW-01, sync y GitHub Releases quedan fuera de alcance. No se autorizan publicaciones remotas reales.

## Próximo hito

Implementar versionado estable opcional, pruebas con Git y remoto simulado, documentación y comprobaciones de candidata. Requiere autorización explícita después de presentar el alcance actualizado.

## Autorización de la ampliación

El responsable indicó «revisado y apruebo. continúa» para implementar el versionado estable opcional descrito en las tareas 6 y 7. La autorización cubre código, pruebas locales y documentación. No autoriza publicaciones remotas reales. Se conservan las evidencias históricas.

## Implementación de la ampliación

Completadas las tareas 6 y 7. El plan estable descubre tags remotos, propone incrementos SemVer y permite elegir versión. La publicación ordinaria no crea tags. La publicación estable exige SHA concreto, comprueba colisiones y verifica el tag remoto. El diario conserva versión, commit y resultados para conciliación.

Si hay cambios sin commit, se publica primero el código con su autorización y se prepara después el plan estable. Se adoptó 0.0.0 como base de cálculo cuando no hay tags estables. La clasificación ambigua requiere indicar el tipo al responsable.

OpenSpec estricto válido. Comprobación `checks/a419efa4-350e-4bcb-9065-694d20a28658.json`.

Candidata `53e1951c04eaa7cefac193355295ec86cf16d74569a73ddd12664704a57c025d`. Pruebas con Git temporal y GitHub simulado, incluidas colisiones concurrentes y fallos de verificación. No se realizaron publicaciones reales. Pendiente de revisión y aceptación humana. Cero ciclos de corrección consumidos.

## Revisión y corrección

El responsable indicó «acepto. continúa» para la candidata 53e1951c04eaa7cefac193355295ec86cf16d74569a73ddd12664704a57c025d. La revisión detectó una carrera al enviar una referencia local de tag. Se corrigió el envío para usar el SHA aprobado y verificar también la referencia local después del envío.

Se consumieron dos ciclos compartidos. El segundo corrigió una prueba que usaba un tag anotado sobre el mismo commit en lugar de un commit diferente. La comprobación final pasó 42 pruebas y está registrada en `checks/b22517ef-35ba-4190-afc0-8408b16c8dab.json`.

La nueva candidata `a9f1d0db3cf9e52255860e4e7487b2b6d15a952288d6f184b81960e15f3258ee` requiere aceptación humana antes de archivar. No se realizaron publicaciones reales.

## Cierre

El responsable indicó «Acepto» para la candidata a9f1d0db3cf9e52255860e4e7487b2b6d15a952288d6f184b81960e15f3258ee. La puerta de cierre confirmó la aceptación y las comprobaciones vigentes.

OpenSpec archivó el cambio en `openspec/changes/archive/2026-12-22-publicacion-git/` y actualizó la especificación `git-publication`. La sugerencia de publicación se consultó localmente. No se crearon remotos, commits ni tags, ni se ejecutó push.
