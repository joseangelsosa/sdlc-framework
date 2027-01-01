## ADDED Requirements

### Requirement: Operaciones locales de prueba

El framework SHALL permitir operaciones locales de arranque, parada, reinicio y pruebas sin especificación si no modifican archivos del proyecto. SHALL aplicar SDLC a cambios del proyecto, instaladores, infraestructura, flujos de despliegue y despliegues de producción.

#### Scenario: Arranque local de una aplicación existente
- **WHEN** la persona pide levantar el entorno local con comandos existentes y se confirma que no modifican archivos del proyecto
- **THEN** la sesión ejecuta la operación dentro de los permisos disponibles sin abrir un cambio OpenSpec

#### Scenario: Pruebas y reinicio locales
- **WHEN** la persona pide ejecutar pruebas existentes, parar o reiniciar servicios locales sin modificar archivos del proyecto
- **THEN** la sesión realiza la operación sin iniciar un ciclo SDLC y permite temporales aislados externos o en ubicaciones locales ignoradas destinadas a la prueba sin alterar datos preexistentes

#### Scenario: Defecto de arranque
- **WHEN** una prueba revela un defecto que requiere modificar archivos del proyecto
- **THEN** la sesión informa y aplica SDLC al cambio antes de corregirlo

#### Scenario: Instalador y producción
- **WHEN** la petición incluye implementar o modificar un instalador, infraestructura o un flujo de despliegue, o desplegar a producción
- **THEN** la sesión aplica SDLC y respeta la autorización específica para desplegar a producción

#### Scenario: Efectos inciertos
- **WHEN** no se puede determinar el destino o los efectos de una operación, o estos son potencialmente destructivos
- **THEN** la sesión aclara el alcance antes de ejecutarla
