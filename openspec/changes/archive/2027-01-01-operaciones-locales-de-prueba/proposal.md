## Why

Una petición de arranque local para probar una aplicación existente puede confundirse con un cambio del proyecto y abrir una especificación innecesaria.

## What Changes

- Delimitar las operaciones locales de ejecución y prueba que no modifican el proyecto.
- Mantener SDLC para cambios de código, configuración, documentación, instaladores e infraestructura, y para el trabajo de despliegue en producción.

## Capabilities

### Modified Capabilities
- `spec-workflow`: distinguir operación local de cambios sujetos al flujo.

## Impact

Instrucciones de entrada SDLC y README. Sin cambios en el motor ni en hooks. Propuesta SemVer minor por ampliar de forma compatible la guía pública de uso.
