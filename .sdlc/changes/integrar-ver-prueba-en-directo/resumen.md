# Integrar ver-prueba-en-directo

## Alcance e hito

Definición y plan para distribuir la skill oficial v0.1.0 de forma opcional, con procedencia verificable, protección local y actualización mediante sync. La CLI y el visor permanecen en su repositorio. La persona solicita aprobar definición y plan antes de implementar. Sin commit, push ni publicación.

## Decisiones

- La utilidad actual es `sync.py` y su skill es `$sync`. Se propone añadir `$sdlc-framework-update` como entrada al mismo flujo. La entrada homónima del repositorio del visor corresponde a otro mecanismo; se protegerán las instalaciones locales que colisionen.
- El importador generará un módulo con los bytes oficiales y sus metadatos. La ruta es compatible con el inventario permitido por sync v1.11.0. La skill activa se registra aparte y está deshabilitada por defecto.
- El plan informará versiones y rutas incluso si el contenido no cambia. `ensure` comunicará el aviso al aplicar una entrega. Detectar versiones del visor antes de una entrega requeriría consultar el remoto privado mediante un servicio adicional; no se incluye.
- Las copias manuales se conservan sin bloquear al consumidor que no habilita la gestión. Activar ante una copia manual o actualizar o retirar una copia modificada exige resolver el conflicto. La comprobación de la CLI será explícita y de solo diagnóstico.

## Fuentes y revisión

Fuente oficial: release v0.1.0, commit `10dccb8fd608920bc467fd8880f74c791810fa7f`, blob `628b0db23335808c2596961805601dfec7afb19f`, SHA-256 `5eadb7cc504aed9c2112bd87ed6bf3c1983814dcf6eff249284a81828c98feef`. Se contrastaron contrato 1, skill y código de integración con el inventario y los controles de sync. La propuesta incluye probar la migración con el sync anterior y la CLI oficial en un consumidor temporal.

OpenSpec estricto válido. Revisión funcional sin dudas tras precisar el aviso sin activación, la ausencia de efectos externos y la conservación de copias manuales. La puerta de revisión devuelve `ready` para la huella registrada en `functional-review.json`.

## Hito pendiente

La persona respondió «sí» a la autorización de implementar el plan presentado, con huella `b8c1367c3d60a7434a2b4b131d92c9c83b7001b908109315d8262f204025dcfd`. La autorización cubre implementación y verificación. Commit, push y publicación quedan fuera. La revisión funcional y su huella constan en `functional-review.json`.

## Candidata para aceptación

Huella `3801125b1a224a1ee3f2a738d578497040b90aa7ff6bd95e735714d36204991e`. OpenSpec estricto válido y puerta SDLC `ready`. La comprobación `checks/57a35e40-110b-4968-8130-1b8a6211cd1f.json` acredita 136 pruebas superadas y ninguna omitida. `qa-coverage.json` vincula los 13 escenarios a pruebas ejecutadas.

El consumidor temporal migró con sync v1.11.0, activó y retiró la skill, y recibió el aviso de una versión posterior simulada. La CLI se compiló desde los archivos oficiales fijados y verificados por blob. `doctor`, el diagnóstico del framework y `list` pasaron con Tailscale simulado. No se abrió vídeo. `consumidor-temporal.json` conserva el resultado sanitizado. La configuración real de Tailscale en cada Mac y el paquete binario publicado quedan sin verificar.

Se usaron dos ciclos de corrección. El primero completó la configuración de la fixture temporal. El segundo corrigió la recuperación de procedencia tras migrar con sync antiguo y amplió las pruebas de importación, actualización activa y planes obsoletos. La revisión técnica confirmó la corrección.

Escenarios para aceptación humana

- Habilitar y retirar la copia gestionada con autorización del plan.
- Recibir versiones y rutas al actualizar, con la opción activa o deshabilitada.
- Conservar copias manuales y bloquear cambios sobre copias modificadas.
- Migrar desde v1.11.0 y conservar la procedencia para entregas posteriores.
- Comprobar el contrato de la CLI de forma explícita y mantener la sincronización libre de sesiones y cambios de red.

El archivo de OpenSpec queda pendiente de aceptación de esta candidata. No se realizaron commit, push ni publicación.

## Revisión solicitada después de presentar la candidata

La persona pidió que sync instale la skill sin activación manual y que la skill detecte Tailscale en su primer uso. Se retiró de Video Studio la copia manual instalada durante la prueba. La candidata anterior queda sustituida por la siguiente.

Huella `7049f633004568cac8a694cfe36ac4435fcb043abe72fe001c14483d5f7791cf`. Sync instala la skill por defecto y conserva la exclusión explícita de cada proyecto. Tras una actualización desde v1.11, la utilidad nueva completa la instalación mediante `sync.py ensure`. La entrada SDLC ejecuta ese paso al iniciar la siguiente tarea.

La comprobación `checks/23540c09-de42-4d9c-b567-354fd3a390ec.json` acredita 137 pruebas superadas y ninguna omitida. OpenSpec estricto y la puerta SDLC están listos. El consumidor temporal verificó la instalación mediante sync, el diagnóstico con Tailscale ausente y con Serve sin configurar, y el caso compatible con Tailscale simulado. Las instrucciones oficiales ya ejecutan el diagnóstico en cada uso, incluido el primero. La comprobación de la conducta conversacional de Codex y la configuración real de un Mac quedan fuera de esa evidencia.

## Cierre

La persona indicó «entonces sube a git para probar de nuevo el sync». Se registra su aceptación de la candidata `7049f633004568cac8a694cfe36ac4435fcb043abe72fe001c14483d5f7791cf` y su petición de subir el código. OpenSpec se archivó en `openspec/changes/archive/2026-12-30-integrar-ver-prueba-en-directo`. La prueba mediante sync requiere una etiqueta estable en el origen.
