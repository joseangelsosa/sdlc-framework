## Contexto

El registro .sdlc/framework.lock.json ya conserva origen, versión, commit y huellas. El plan de sync verifica el origen y protege archivos gestionados modificados.

## Decisión

Añadir una operación ensure que consulta el último tag estable y reutiliza plan y apply. La petición de la persona autoriza aplicar automáticamente planes completos sin conflictos. El registro se crea al instalar una versión verificable. Una instalación anterior que no coincida requiere adopción explícita. Las preguntas de configuración y los conflictos bloquean la actualización automática.

La primera skill SDLC de cada tarea ejecuta ensure desde la raíz. Si se actualizan instrucciones, la sesión vuelve a leerlas antes de continuar. La skill sync conserva su procedimiento manual. El repositorio de origen se identifica en su configuración de desarrollo y evita sincronizarse sobre sus propios archivos.

Si el remoto falla y existe un registro válido, se informa de que no pudo comprobarse la versión y se continúa con la instalada. Sin registro se informa del bloqueo.
