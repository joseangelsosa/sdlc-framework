# Proposal

## Why

Una comprobación puede devolver cero sin ejecutar ninguna prueba y habilitar la aceptación de una candidata sin validar el software. FW-02 exige evidencia de ejecución efectiva para las suites de pruebas.

## What Changes

- Distinguir comprobaciones genéricas y suites, con reconocimiento automático de invocaciones directas de `unittest`.
- Registrar resultados estructurados y aplicar una política de omisiones obligatorias y opcionales.
- Exigir evidencia suficiente y vigente en el gate y actualizar las skills relacionadas.

## Capabilities

### New Capabilities

- `test-execution`: Evidencia de ejecución efectiva y política de resultados de suites.

### Modified Capabilities

- `review-and-close`: Exigir resultados efectivos de suites para aceptar y cerrar.

## Impact

Se ajustan la utilidad SDLC, sus pruebas, las skills pertinentes y la documentación. Se conserva la configuración existente para invocaciones reconocibles y comandos genéricos. Se utiliza Python estándar y se verifica la distribución con el manifiesto y sync. Video Studio queda fuera de las modificaciones. La posible publicación compatible v1.1.1 requiere autorización específica.
