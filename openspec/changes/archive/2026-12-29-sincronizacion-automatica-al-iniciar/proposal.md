## Why

Las personas que usan el framework pueden olvidar ejecutar sync y trabajar con una versión antigua.

## What Changes

- Comprobar la versión estable al iniciar la primera skill SDLC de una tarea.
- Aplicar automáticamente las actualizaciones gestionadas sin conflictos ni decisiones pendientes, usando el registro de instalación existente.
- Informar de la versión y de los bloqueos. Conservar los cambios locales y las decisiones de configuración.

## Capabilities

### Modified Capabilities

- `framework-sync`: comprobación y sincronización automática al iniciar SDLC.

## Impact

Afecta a sync, las instrucciones de entrada, la documentación y las pruebas. Se propone una versión menor por añadir sincronización automática autorizada al flujo público.
