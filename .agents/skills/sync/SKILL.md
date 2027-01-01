---
name: sync
description: Comprueba si el Framework SDLC está instalado y qué versión tiene cuando la persona lo pregunta. Inicializa, adopta y sincroniza sus componentes desde versiones estables Git.
---

# Sincronizar el Framework SDLC

La entrada SDLC ejecuta `sync.py ensure` al comenzar una tarea. Esta operación aplica automáticamente planes completos sin conflictos según la autorización del proyecto. Usa esta skill para resolver conflictos, adopciones o decisiones pendientes y para sincronizaciones manuales.

Si la persona solo pregunta si el framework está instalado o qué versión tiene, lee primero `.sdlc/framework.lock.json` y comprueba las huellas SHA-256 de los archivos gestionados disponibles dentro del proyecto. Contrasta las rutas con el manifiesto y no sigas enlaces fuera del proyecto. Considera también la skill generada del visor cuando figure en el registro y contrasta su huella con `visor.installed_sha256`. Informa de la versión y el commit registrados, de los archivos ausentes o distintos y de los límites de verificación. Esta consulta local funciona sin conexión. Si falta el registro, explica que no hay una instalación verificable y cómo iniciar la incorporación o adopción. Si es inválido o ilegible, informa del problema sin reemplazarlo y solicita revisar la adopción. No apliques un plan ni instales componentes por una consulta informativa. Si se solicita comparar con la versión remota, usa la planificación de sync e identifica por separado la versión instalada y la propuesta.

En los proyectos consumidores del framework, mantén las personalizaciones fuera de los componentes gestionados por sync, incluidos los archivos de las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y el registro `.sdlc/framework.lock.json` para identificar esos archivos. No los edites para adaptar el flujo a un proyecto concreto. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización. Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben realizarse en su repositorio de origen para distribuirlas mediante sync.

Al informar del resultado de la incorporación, adopción o actualización, recuerda esta regla al proyecto consumidor.

1. Ejecuta `python3 -B tools/sdlc/sync.py plan` desde la raíz del proyecto. Si falta la utilidad, sigue la incorporación inicial documentada en el repositorio del framework.
2. Revisa `configuration` si aparece. Muestra los modelos elegidos por perfil y señala cuándo vence la revisión de la política. Si hay preguntas, formula solo las pendientes mediante el selector interactivo de Codex según sdlc. Presenta las recomendaciones cuando existan. Transcribe las respuestas reales a un archivo temporal JSON con las claves del plan y vuelve a planificar con `--answers RUTA_JSON` antes de `plan`. Conserva las respuestas de las rondas anteriores. Para `checks`, consulta las instrucciones y comandos existentes del proyecto y propón una lista explícita de identificadores, argumentos y plazos para confirmar. Si la persona solicita cambiar una selección existente, usa las claves de `editable` y confirma el valor nuevo. Si el resultado es `current` y todas las decisiones están completas, informa del estado y termina sin escrituras.
3. Para una instalación anterior sin registro, solicita el commit de origen si aún no consta. Ejecuta `python3 -B tools/sdlc/sync.py --adopt SHA_COMPLETO plan` y presenta las diferencias. La adopción registra únicamente componentes verificados.
4. Presenta versión, commit, novedades, operaciones y conflictos del plan. Si hay conflictos, detente y solicita su resolución explícita. Conserva los archivos locales.
5. Solicita autorización expresa para el plan concreto. Tras recibirla, ejecuta `python3 -B tools/sdlc/sync.py apply --approve HUELLA`, conservando los mismos argumentos globales del plan, incluidos origen, adopción o archivo de respuestas cuando correspondan.
6. Si el plan quedó obsoleto, presenta uno nuevo para autorización. Tras adoptar, consulta el plan de actualización por separado. Informa del resultado y del registro verificado.

No actives hooks, instales dependencias ni ejecutes commits, publicaciones o despliegues.

Comunica `visor_update` cuando aparezca en el plan o en el resultado de `ensure`. Sync instala la skill del visor por defecto. Usa `--visor disable` antes de `plan` para excluirla y conserva la opción al aplicar. `--visor enable` revierte la exclusión. Después de actualizar desde un sync anterior a esta integración, ejecuta `sync.py ensure` con la utilidad nueva para completar la migración si queda pendiente. Consulta `$sdlc-framework-update` para el diagnóstico y los conflictos.

Para completar una migración hecha con una utilidad anterior, vuelve a ejecutar sync con la utilidad nueva. Si cambió el modelo principal, informa que un nuevo hilo de Codex puede ser necesario para cargarlo.

## Versionado semántico

Al presentar una actualización, explica la diferencia entre las versiones en términos de mayor, menor o parche. Consulta los cambios publicados para decir qué afecta al proyecto y mostrar instrucciones de adaptación disponibles antes de pedir autorización. Si el número mayor cambia y las notas no detallan el impacto, indica que falta confirmar qué requiere adaptación. En `0.x.y` indica que el proyecto sigue en desarrollo inicial y comprueba las notas para determinar la compatibilidad.
