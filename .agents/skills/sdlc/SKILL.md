---
name: sdlc
description: Usa esta skill para cualquier cambio del proyecto, también cuando la persona describe una necesidad de cambio del proyecto, aunque no nombre SDLC. Dirige las fases del framework y OpenSpec hasta el cierre.
---

# Entrada al ciclo SDLC

## Comprobación de versión al iniciar

Al comenzar una tarea, la primera skill SDLC ejecuta desde la raíz `python3 -B tools/sdlc/sync.py ensure`. Hazlo una vez por tarea, también si se invoca directamente una fase. La autorización del proyecto para este flujo permite aplicar automáticamente un plan completo sin conflictos ni preguntas pendientes.

Si el resultado incluye `visor_update`, comunica las versiones anterior y nueva, las rutas afectadas y si la skill está habilitada.

Comunica la versión instalada o actualizada. Si se aplicó una actualización, vuelve a leer las instrucciones de la skill y de la fase antes de continuar. Si el origen no está disponible y existe un registro válido, informa de que no se pudo comprobar la versión y continúa con la instalada. Si hay conflictos, falta configuración o no existe un registro verificable, informa del bloqueo y usa `sync` para resolverlo. Si cambió la configuración del modelo de Codex, puede ser necesario abrir un hilo nuevo.

Si `ensure` devuelve `action: unavailable`, consulta `reason`. Ante `dns` y una posible restricción de red de la sesión, intenta una sola consulta de lectura con `python3 -B tools/sdlc/sync.py plan` usando el mecanismo de permisos de red admitido por la herramienta. Si funciona, repite `ensure` con los mismos permisos autorizados. Si se deniega el permiso o falla la consulta, conserva la instalación y comunica la causa disponible. No cambies credenciales ni la configuración de red. Un fallo de resolución no demuestra que el servidor esté caído.

## Uso obligatorio

Dirige todo cambio del proyecto mediante OpenSpec y las fases SDLC, incluidos ajustes pequeños de código, documentación o configuración. No decidas omitir el framework por el tamaño o la importancia aparente. Ajusta el detalle de los artefactos al alcance y registra las decisiones y evidencias en `.sdlc/changes/ID/`.

## Operaciones locales de prueba

Arrancar, parar o reiniciar un entorno local con los comandos existentes, y ejecutar pruebas existentes, son operaciones de verificación. Si no modifican archivos del proyecto, ejecútalas sin abrir OpenSpec ni iniciar un ciclo SDLC. Los temporales aislados pueden guardarse fuera del proyecto o en ubicaciones locales ignoradas destinadas a esa prueba, sin alterar datos preexistentes.

Si hace falta modificar código, pruebas, scripts, configuración o documentación que se conservarán en el proyecto, aplica SDLC al cambio antes de hacerlo. Implementar o modificar instaladores, infraestructura y flujos de despliegue, así como desplegar a producción, también sigue SDLC. El despliegue a producción requiere su autorización específica.

Comprueba el destino y los efectos del comando. Ante efectos inciertos o potencialmente destructivos, aclara el alcance antes de ejecutar. Si una prueba revela un defecto, informa y aplica SDLC antes de corregirlo.

Si consideras que un cambio concreto debe quedar fuera del flujo, presenta su alcance, la omisión propuesta y el motivo. Espera autorización expresa de la persona y registra su respuesta, alcance y motivo en `.sdlc/` antes de actuar fuera del flujo. Sin autorización expresa, sigue el SDLC. Una respuesta ambigua o el silencio no autorizan la omisión y una excepción no cubre cambios posteriores. Commit, publicación y despliegue conservan sus autorizaciones específicas.

En los proyectos consumidores del framework, mantén las personalizaciones fuera de los componentes gestionados por sync, incluidos los archivos de las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y el registro `.sdlc/framework.lock.json` para identificar esos archivos. No los edites para adaptar el flujo a un proyecto concreto. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización. Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben realizarse en su repositorio de origen para distribuirlas mediante sync.

1. Lee AGENTS.md, la petición, las especificaciones vigentes y los cambios activos de OpenSpec. Identifica el cambio pertinente; si hay varios candidatos pertinentes, pide elegir. Un cambio ajeno no se convierte en el actual por ser el único activo.
2. Usa sdlc-definir para analizar la necesidad y resolver dudas de negocio. Usa sdlc-planificar para generar los artefactos OpenSpec. Realiza una segunda lectura funcional de los artefactos antes de construir, según esa skill.
3. Si quedan dudas funcionales, pregunta antes de implementar. Incorpora las respuestas, actualiza los artefactos y repite la revisión. Si no quedan dudas, registra la revisión y continúa al hito sin solicitar aprobación de la ficha ni del plan.
4. Antes de implementar ejecuta python3 tools/sdlc/sdlc.py refinement --change ID --require-review. Si bloquea, vuelve a planificación o definición según el motivo. Usa sdlc-implementar para construir, sdlc-revisar para contrastar la candidata y sdlc-cerrar tras la aceptación humana.
5. Presenta el alcance y el hito en el resumen. Una indicación inequívoca de continuar autoriza el paso presentado. Conserva las decisiones y resultados en .sdlc/changes/ID/resumen.md.

Una persona asume todas las responsabilidades por defecto. Respeta las asignaciones explícitas y los permisos. Al retomar, consulta el resumen, OpenSpec y checks; ejecuta resume --change ID mediante la utilidad local. Inspecciona ejecuciones pendientes y registra la decisión humana con reconcile antes de repetir comandos de efectos inciertos. Consulta cycles --change ID para el presupuesto compartido.

## Inicio de fase

Antes del primer mensaje funcional, ejecuta `python3 -B tools/sdlc/sdlc.py phase-identity --phase definición`. El comando funciona sin un cambio OpenSpec. Comunica el mensaje de fase, por ejemplo «Definición en curso». Conserva los datos técnicos para el registro. Si el proveedor acredita el modelo efectivo y difiere del configurado o solicitado, o de la política cuando ambos faltan, comunica la discrepancia con su evidencia. Si el comando no está disponible, anuncia la fase con los datos que tengas.

Al iniciar una especificación nueva, consulta los límites de uso con la herramienta de Codex disponible para la cuenta de la sesión, como `get_usage_limits`. En el primer mensaje funcional, indica el porcentaje restante de «5 h» y «semanal». Usa el bloque general de Codex (`rateLimitsByLimitId.codex` o su formato anterior en `rateLimits`) y distingue las ventanas de 300 y 10080 minutos. Si la herramienta devuelve porcentaje consumido, calcula 100 menos ese valor y acota el resultado entre 0 y 100. Si una ventana carece de dato válido o la herramienta no está disponible, indica «no disponible» para la ventana correspondiente y continúa. Para las 5 h, usa resetsAt de la ventana de 300 minutos cuando sea una marca Unix futura en segundos y convertible. Consulta la zona horaria local del usuario con codex_apps_client_time_context si está disponible. Muestra la hora en esa zona e identifícala junto al porcentaje de 5 h, por ejemplo «5 h: 60 %, reinicio a las 16:30 (Madrid)». Incluye la fecha si es otro día local. Si falta el porcentaje, indica «no disponible» y muestra el reinicio válido. Si la marca falta, no es numérica y finita, queda fuera de rango, ya pasó o se desconoce la zona del usuario, omite la hora y conserva los datos disponibles. La cuota semanal se muestra sin hora de reinicio. Comunica los porcentajes en el hilo y evita guardar datos de cuenta en el proyecto. Omite este aviso al retomar una especificación existente.

Repite el aviso al cambiar de fase y comunica su resultado al terminar. Identifica al agente activo en las actualizaciones de progreso. Cuando exista el cambio OpenSpec, registra el inicio y fin de las fases realizadas por la sesión principal mediante `worklog` con el nombre `principal`. Si empezó antes de existir el cambio, registra el inicio al tener el identificador y trata la fecha como fecha de registro.

Para evitar omitir el reinicio válido, usa `python3 -B tools/sdlc/usage_notice.py` para preparar el aviso inicial. Pasa únicamente los valores numéricos disponibles con `--five-used`, `--weekly-used` y `--reset`, y la zona IANA con `--timezone`. Omite los argumentos ausentes y comunica la salida completa en el primer mensaje funcional. No guardes los valores de cuenta en los archivos del proyecto.

## Preguntas en Codex

Cuando necesites una decisión de la persona, usa la herramienta de entrada interactiva disponible en Codex, como message_user.request_user_input o request_user_input_async, según las herramientas disponibles. Envía cada pregunta y sus opciones mediante la herramienta para que se puedan seleccionar con un clic. Coloca primero la opción recomendada y termina su texto con (recomendado) cuando exista fundamento. Explica el motivo en la descripción.

Envía opciones mutuamente excluyentes según el esquema de la herramienta, normalmente de dos a tres por pregunta. El cliente añade la opción de texto libre cuando la admite. Evita añadir una opción «Otro» duplicada. Si solo necesitas texto libre y no hay opciones razonables, formula una pregunta abierta. No presentes opciones como una lista de texto para que la persona las escriba. Si la pregunta tiene opciones y la herramienta no está disponible, informa de esa limitación y deja pendiente la decisión que requiere respuesta hasta disponer del selector. Registra la respuesta real e incorpórala antes de continuar.

## Política de modelos

Consulta tools/sdlc/model-policy.json. Antes de delegar ejecuta python3 tools/sdlc/sdlc.py agents --change ID --check-policy. Usa las asignaciones del proyecto y contrástalas con los perfiles y el modelo principal configurado en .codex/config.toml. Las recomendaciones del catálogo son alternativas para la configuración inicial y el sync. No solicites modelos fuera de la política. Si Codex informa de una configuración distinta, comunica la diferencia y corrígela antes de delegar. La configuración de la sesión puede haber sido sobrescrita por el cliente. Comprueba el modelo de contexto cuando esté disponible y registra el modelo efectivo solo con evidencia del proveedor.

La sesión principal coordina las fases, dirige a los subagentes e implementa el hito. Su modelo recomendado es GPT-6 Luna. Usa `sdlc-revisor` para análisis habitual y revisión técnica, con GPT-6.1 Terra recomendado. Usa `sdlc-analista-funcional` cuando el análisis afecte a reglas de negocio, compatibilidad del contrato o criterios de aceptación críticos, y `sdlc-qa` para la cobertura de QA. Ambos recomiendan GPT-6.2 Sol. La sesión principal integra los resultados y conserva las decisiones de la persona. Si la sesión carece de un perfil, comunica la limitación e identifica correctamente qué modelo o perfil hace el trabajo que pueda asumir la sesión principal.

## Actividad de agentes

Antes de invocar un agente, consulta sus perfiles con python3 tools/sdlc/sdlc.py agents --change ID y anuncia en la conversación qué agente comienza, su tarea y el modelo solicitado o heredado. Después de iniciar la invocación, registra python3 tools/sdlc/sdlc.py worklog --change ID --event start --agent NOMBRE --phase FASE. Añade --runtime-id si Codex proporciona el identificador y --requested-model si se solicitó un modelo al invocar. Conserva el run devuelto.

Registra el modelo efectivo con --effective-model y --evidence solo si los metadatos del entorno lo acreditan y consta --runtime-id. Si no hay evidencia, conserva el estado sin verificar en el registro técnico y omítelo en los avisos habituales. Comunica las diferencias acreditadas con el modelo configurado o solicitado, o con la política si ambos faltan. Revisa cualquier diferencia entre el perfil, la solicitud y el modelo observado. Al terminar registra worklog --change ID --event end --run RUN --status completed, failed o cancelled y comunica el resultado. Puedes registrar el modelo efectivo al terminar si entonces hay evidencia. La sesión principal usa el nombre principal para sus propias fases. Consulta el historial con worklog --change ID.

## Versionado semántico

Usa SemVer `MAYOR.MENOR.PARCHE` para el framework y los proyectos que dirige. Identifica el contrato público del proyecto, lo que ofrece a sus usuarios e integraciones y que estos pueden usar según la documentación. Incluye flujos, formatos de datos, configuraciones y comandos cuando formen parte de ese compromiso.

- **Mayor (`major`)** si cambia algo de forma incompatible y quien lo usa debe adaptarse. Ejemplo: `1.4.2 → 2.0.0` al retirar un formato exportado que otras herramientas necesitan.
- **Menor (`minor`)** si añades una función compatible o anuncias la retirada futura de una función que sigue disponible. Ejemplo: `1.4.2 → 1.5.0` al añadir un nuevo formato de exportación sin cambiar los anteriores.
- **Parche (`patch`)** si corriges un comportamiento incorrecto y conservas la compatibilidad. Ejemplo: `1.4.2 → 1.4.3` al corregir una fecha incorrecta en la exportación.

Para una versión con varios cambios, aplica el nivel mayor requerido. Explica qué seguirá funcionando, qué se añade, qué se corrige y qué requiere adaptación. Basa la propuesta en el efecto observable. `0.x.y` identifica desarrollo inicial. `1.0.0` declara el contrato público estable. Conserva intacto cada tag publicado. Consulta [SemVer 2.0.0](https://semver.org/lang/es/).
