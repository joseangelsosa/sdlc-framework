# Comprobaciones al cerrar y actividad de agentes

## Why
El cierre puede detenerse por falta de pruebas que el propio framework puede ejecutar. La actividad y los modelos de los agentes carecen de un registro visible.

## What Changes
- Ejecutar automáticamente las comprobaciones configuradas que falten o hayan quedado antiguas antes de aceptar o cerrar.
- Mostrar y registrar el inicio y fin de cada agente, su modelo solicitado y el efectivo cuando haya evidencia.
- Inspeccionar los perfiles de Codex y señalar diferencias de modelo o falta de información.

## Capabilities
### Modified Capabilities
- `test-execution`: completar comprobaciones antes del cierre.
- `continuity`: conservar actividad y datos de modelo por invocación.

## Impact
Utilidad local, skills de revisión y cierre, registro del flujo y documentación.
