# Diseño

## Contexto

El framework utiliza Python local, Git y registros SDLC. La publicación será una fase independiente posterior al cierre.

## Decisiones

- Extender project.json con un bloque opcional de publicación. Usar el nombre configurado del proyecto y, si falta, el directorio raíz normalizado. Aplicar el prefijo solo si el nombre normalizado aún no lo incluye. Validar nombres vacíos y referencias Git.
- Separar la coordinación y la inspección Git de una interfaz de proveedor. El adaptador GitHub usará gh con argumentos separados y respuestas estructuradas cuando estén disponibles.
- Ofrecer inspección de solo lectura y un plan con identidad del destino, rama, HEAD, selección y acciones. Vincular autorización al plan y revalidar antes de cada efecto relevante. Registrar resultados y detenerse ante efectos inciertos.
- Revisar archivos rastreados, preparados y no rastreados. Detectar patrones de secretos y temporales, advertir límites de detección y exigir revisión humana. No preparar indiscriminadamente archivos ni alterar cambios ajenos preparados sin autorización.
- Comprobar identidad y visibilidad del repositorio existente, autenticación y relación de referencias antes del push. Permitir avance rápido o rama remota ausente. No reemplazar remotos incompatibles ni usar force. Verificar la referencia remota tras el push.

- Tras el cierre, sugerir publicar y mantener el proyecto local ante silencio o rechazo. La sugerencia identifica el destino y solicita confirmación explícita.
- Comprobar `gh auth status` antes de planificar. El inicio de sesión interactivo se ofrece tras la confirmación. Si una operación requiere el conector de Codex, la persona completa su conexión en la interfaz de Codex. Las sesiones de gh y del conector son independientes.

## Límites y riesgos

Los detectores pueden omitir secretos. La revisión humana sigue siendo necesaria. Las consultas y las escrituras remotas pueden fallar entre pasos. Conservar el estado observado y exigir conciliación antes de repetir efectos inciertos. No se activan hooks ni se publican cambios del framework durante este desarrollo.

## Despliegue

La configuración es opcional. Los proyectos existentes conservan su flujo actual si no invocan la skill.

## Ampliación funcional de versionado

Los commits y tags Git son la fuente de verdad. Una publicación ordinaria continúa sin tags. El modo estable añade al plan la versión actual remota, clasificación, propuesta, elección del responsable, destino y SHA del commit aprobado. El futuro FW-01 podrá consumir tags estables. La skill sync y GitHub Releases quedan fuera de alcance.

- Consultar referencias de tags del remoto y ordenar componentes numéricos SemVer. Aceptar solo vMAJOR.MINOR.PATCH sin ceros iniciales salvo el cero. Ignorar prereleases y otras etiquetas. Las etiquetas locales sin publicar no determinan la versión actual.
- Usar la clasificación explícita del responsable o evidencia inequívoca de cambios incompatibles, funcionalidades o correcciones. Ante ambigüedad solicitar clasificación. Sin versiones estables, proponer desde 0.0.0 aplicando el incremento elegido. Permitir una elección superior válida y disponible.
- Vincular el plan y su huella al modo de publicación, versión, destino y commit exacto. Si el commit aún debe crearse, publicar primero el código autorizado y presentar el SHA resultante para autorizar el tag. Revalidar referencias locales y remotas antes de cada escritura.
- Crear y enviar solo la referencia elegida sin force. Resolver tanto tags ligeros como anotados hasta el commit y comparar con el SHA aprobado. Una colisión, incluso concurrente, detiene el proceso.
- Extender el diario existente con versión, commit y resultados de creación local, envío y verificación. Ante fallos o respuestas inciertas conservar los efectos observados y exigir conciliación antes de repetir. No borrar ni mover tags durante la recuperación.
- Mantener la lógica SemVer y las operaciones Git en el núcleo reutilizable. El adaptador conserva la responsabilidad de acceso al proveedor.
