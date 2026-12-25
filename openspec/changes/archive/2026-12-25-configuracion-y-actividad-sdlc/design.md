## Context

Sync ya protege archivos mediante huellas y aplica un plan autorizado. Project JSON contiene comprobaciones, presupuesto, responsabilidades y publicación. Codex carga los modelos desde TOML. La política del framework conserva recomendaciones, catálogo permitido y fecha de revisión.

## Decisions

- Guardar elecciones en `.sdlc/project.json` y ofrecer preguntas estructuradas por ruta. Admitir respuestas parciales y mantener las claves fuera del asistente. Las excepciones de pruebas forman parte de la selección de comprobaciones. Publicación es opcional, con proveedor y visibilidad fijados por la integración. Los datos condicionales se preguntan solo si aplica.
- Planificar la configuración sin escribir. Aceptar un JSON de respuestas para Codex o terminal y vincular valores, archivos observados y operaciones a la huella concedida. Integrar project JSON y los TOML derivados en la verificación y recuperación existente. Mantener el origen Git y distinguir huellas verificadas de archivos personalizados de forma autorizada.
- Considerar las asignaciones del proyecto como política aplicable dentro del catálogo permitido. Revisar elecciones en cada sync y pedir sustitución solo si faltan, se invalidan o el usuario solicita editar. Dejar recomendaciones sujetas al catálogo permitido y a revisión de disponibilidad, capacidad y coste.
- Si se exigen patrones, especificar los aplicables en OpenSpec, justificar responsabilidades y comprobar el cumplimiento en revisión. Si se desactivan, trabajar con la arquitectura existente y evitar introducir patrones como requisito general. Si una especificación vigente exige uno para un caso concreto, resolver la discrepancia funcional antes de construir.
- Ofrecer una consulta de actividad para la primera comunicación funcional, antes de que exista un identificador de cambio. Registrar la fase en cuanto exista. Identificar fase, agente y estado del modelo en el aviso de inicio y fin. Solo presentar el modelo efectivo con evidencia de ejecución.

## Migration

Los comandos existentes conservan la lectura de configuraciones anteriores. Sync solicita valores ausentes y conserva valores explícitos válidos. Para una migración con configuración dentro del primer plan se usa la utilidad nueva desde una copia temporal de la versión objetivo. Si se actualizó con un cliente anterior, el siguiente sync completa la configuración. Codex puede necesitar un nuevo hilo para cargar la selección principal.
