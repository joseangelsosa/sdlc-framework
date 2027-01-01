## Decisión

Clasificar la petición por sus efectos. Ejecutar comandos existentes para iniciar, detener o reiniciar servicios locales y ejecutar pruebas existentes no requiere crear un cambio OpenSpec si no se modifican archivos del proyecto. Los temporales aislados pueden quedar fuera del proyecto o en ubicaciones locales ignoradas destinadas a la prueba, sin alterar datos preexistentes.

## Límites

Si la operación requiere modificar archivos que se conservan en el proyecto, se aplica SDLC al cambio. Implementar instaladores, infraestructura o flujos de despliegue y desplegar en producción permanecen dentro del alcance SDLC y de sus autorizaciones específicas. Si aparece un defecto, informar y aplicar el flujo antes de corregirlo. Ante efectos inciertos o potencialmente destructivos se aclara el alcance antes de ejecutar.

## Verificación

Contrastar las instrucciones y el README con los escenarios positivos y negativos del delta. Ejecutar la suite configurada y validar OpenSpec.
