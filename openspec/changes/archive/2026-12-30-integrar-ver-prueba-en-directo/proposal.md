## Why

Los consumidores necesitan la skill oficial del visor y sus actualizaciones sin instalar el visor en el núcleo ni perder adaptaciones locales.

## What Changes

- Distribuir una copia generada de la skill oficial, fijada a la entrega v0.1.0 y a su commit, con huella verificable.
- Instalar la skill mediante sync por defecto, permitir excluirla por proyecto y proteger instalaciones manuales. Comunicar versiones y rutas al actualizar el framework.
- Exponer `$sdlc-framework-update` como entrada al flujo existente de `$sync` y documentar la operación y los requisitos de cada Mac.
- Verificar compatibilidad con contrato 1 y probar migración, conflictos y un consumidor temporal.

## Capabilities

### New Capabilities
- `visor-skill`: distribución opcional y trazable de la skill del visor.

### Modified Capabilities
- `framework-sync`: informar y gestionar cambios de la skill opcional mediante el plan existente.

## Impact

Cambian el inventario distribuido, sync, sus instrucciones y las guías. El visor y la CLI siguen en su repositorio. Se propone versión menor: se añade una opción compatible con consumidores existentes. No se incluyen commit, push ni publicación.
