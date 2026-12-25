## Why

Los proyectos consumidores necesitan decidir cómo se desarrolla su aplicación y qué configuración utiliza SDLC. La actividad debe identificar al agente y el estado de verificación del modelo desde la definición funcional.

## What Changes

- Incorporar configuración explícita al inicializar o sincronizar incluso con una versión al día.
- Aplicar una política de patrones por proyecto y un presupuesto configurable de correcciones.
- Configurar el modelo principal y los perfiles SDLC con revisión en cada sync.
- Anunciar y registrar la actividad de la sesión principal desde definición y mantener la trazabilidad de las delegaciones.

## Capabilities

### Modified Capabilities

- `framework-sync`: recoge decisiones y aplica configuración junto a los componentes autorizados.
- `code-generation`: aplica la política de patrones y el presupuesto elegidos.
- `model-policy`: separa recomendaciones de las asignaciones del proyecto.
- `continuity`: muestra la actividad desde la primera fase funcional.

## Impact

Afecta a las herramientas y skills del framework, la configuración local de cada consumidor y los perfiles gestionados. La revisión de arquitectura del proyecto piloto queda fuera del hito.
