## ADDED Requirements

### Requirement: Diagnóstico de acceso al origen
El framework SHALL distinguir fallos de resolución, acceso y conexión sin revelar datos sensibles. La entrada SDLC SHALL permitir un reintento de lectura mediante los permisos disponibles cuando se sospeche una restricción de red.

#### Scenario: Resolución restringida
- **WHEN** Git no puede resolver el origen y existe una instalación registrada
- **THEN** se conserva la instalación y se identifica la resolución como causa posible, sin afirmar que el servidor esté caído

#### Scenario: Reintento autorizado
- **WHEN** la consulta de lectura funciona con los permisos de red disponibles
- **THEN** se repite la comprobación normal respetando los controles de sync

#### Scenario: Acceso denegado
- **WHEN** Git informa de un fallo de autenticación o se deniega el permiso de red
- **THEN** no se exponen credenciales y se conserva la instalación
