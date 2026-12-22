# Proposal

## Why

Los proyectos mantienen copias del framework sin identificar su origen ni disponer de una actualización segura. FW-01 permitirá inicializar y adoptar proyectos y sincronizarlos con versiones estables publicadas.

## What Changes

- Incorporar la skill de proyecto `sync` y una utilidad local de inspección y actualización.
- Distribuir componentes mediante un manifiesto versionado y registrar su origen exacto en `.sdlc/framework.lock.json`.
- Detectar versiones mediante tags Git estables y proteger modificaciones locales y archivos propios.
- Verificar la adopción y sincronización con el estado real de Video Studio mediante una copia aislada.

## Capabilities

### New Capabilities

- `framework-sync`: Inicialización, adopción y sincronización segura de componentes distribuibles.

### Modified Capabilities

Ninguna. Se reutiliza el versionado de publicación sin cambiar su contrato.

## Impact

Nuevos manifiesto, skill, utilidad y pruebas locales. Se reutilizan Git, Python estándar y la lógica SemVer existente. No se requieren dependencias adicionales. La candidata prevista es v1.1.0, cuya publicación queda sujeta a sdlc-publicar y autorización específica.
