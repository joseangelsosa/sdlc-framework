# Propuesta

## Why

La definición actual permite pasar de una petición breve a un plan sin explorar sistemáticamente las reglas de negocio y las dudas. Esto deja decisiones de producto implícitas durante la generación de código.

## What Changes

- Incorporar análisis funcional de actores, objetivos, reglas, datos y excepciones pertinentes.
- Presentar dudas con respuestas sugeridas y justificación, permitir respuestas libres y refinar en varias rondas.
- Conservar decisiones y aprobación humana de la especificación funcional antes de implementar.
- Comprobar que no queden decisiones críticas abiertas y que la aprobación corresponda a la versión vigente.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `spec-workflow`: ampliar la definición y la aprobación con refinamiento funcional verificable.

## Impact

Cambian las skills de definición, planificación e implementación, la utilidad local de comprobación y la documentación. Los registros se guardan por cambio sin dependencias externas.
