# FW-01 — Distribución y sincronización

## Alcance e hito

Alcance aprobado para inicialización, adopción, sincronización y distribución verificable. Hito propuesto de implementación en las tareas OpenSpec 1–4, con pruebas locales y demostración sobre copia aislada de Video Studio. Pendiente de autorización para implementar.

## Decisiones

El responsable del proyecto indicó «apruebo. continúa» al alcance presentado en la conversación. Autoriza preparar y validar el plan mediante sdlc-planificar. La implementación requiere aprobación del hito presentado. La publicación v1.1.0 requiere autorización específica mediante sdlc-publicar.

## Ciclos

Cero ciclos consumidos. Presupuesto compartido de dos ciclos.

## Candidata y comprobaciones

Artefactos en `openspec/changes/distribucion-y-sincronizacion/`. Aún no existe candidata de implementación.

## Plan validado

OpenSpec estricto válido, 4/4 artefactos completos. Tareas 1–4 cubren distribución, Git y SemVer, adopción, planificación, aplicación autorizada, skill y demostración aislada con Video Studio.

Comprobación de planificación `checks/6f7b699e-deaa-4134-87dd-6da162284edb.json` superada con 42 pruebas. Huella `dc5fb207fa31a5a67fbee2bfd32e0dd42cfd16111888185951323b05ce123613`. Esta comprobación acredita el estado previo a implementar.

## Próximo hito

Pendiente de autorización expresa para implementar las tareas 1–4 mediante sdlc-implementar. Repetir las comprobaciones sobre la candidata resultante y presentar escenarios para aceptación humana.

## Autorización de implementación

El responsable indicó «corrige y continuams» para el hito presentado. Se corrige el diseño para mantenerlo agnóstico de aplicaciones. La demostración solicitada se conserva como evidencia de integración independiente del núcleo. Se autoriza implementar las tareas 1–4 mediante sdlc-implementar.

## Implementación y revisión

Completadas las tareas 1–4. El diseño mantiene la independencia respecto a aplicaciones. El manifiesto declara 18 componentes distribuibles. La skill presenta planes de Git, exige autorización vinculada a su huella y conserva cambios locales ajenos a la actualización. La utilidad verifica la instalación y conserva copias temporales si falla la restauración.

La revisión detectó una carencia en la recuperación persistente. Se reservó el primer ciclo para corregirla. El segundo ciclo corrigió la simulación de fallo de restauración en macOS, donde la ruta temporal requería resolución. Ambos registros están en `corrections/`. Presupuesto agotado, dos ciclos consumidos.

La demostración en una copia aislada de Video Studio acreditó nueve archivos de origen en `2128e3f094f83a18975448aeae84801a025ce04e`, diez operaciones de actualización, 18 componentes verificados y 67 archivos propios preservados. El tag v1.1.0 fue sintético y temporal. No se modificó el proyecto original. Evidencia `demo-sync-result.json` y procedimiento `demo-sync.py`.

La consulta real de GitHub confirmó v1.0.0 en 8ea8333170084ef048239e56f9956cc5802c198e. Esa versión todavía carece de sync. La publicación real de v1.1.0 sigue pendiente.

OpenSpec estricto válido. Comprobación final `checks/70b9c1db-0d06-4e60-ade3-a7aece2abc24.json` superada con 52 pruebas. Candidata `97bf49adc8bee91d1fe83f218122ef487a5eee3014aedbbe7d8ac71e11897ac6`. La revisión semántica y los hallazgos resueltos constan en `review.json`. Pendiente de aceptación humana antes de archivar.

## Cierre

El responsable indicó «sí acepto» para la candidata `97bf49adc8bee91d1fe83f218122ef487a5eee3014aedbbe7d8ac71e11897ac6`. La puerta SDLC registró la aceptación y `--require-accepted` confirmó su vigencia antes del archivo.

OpenSpec archivó el cambio en `openspec/changes/archive/2026-12-22-distribucion-y-sincronizacion/` y creó la especificación `openspec/specs/framework-sync/spec.md`, validada en modo estricto.

La sugerencia local de publicación identifica GitHub, repositorio sdlc-framework, visibilidad privada y rama main. No se ejecutó commit, push ni creación de tag. La publicación de v1.1.0 requiere autorización específica mediante sdlc-publicar.
