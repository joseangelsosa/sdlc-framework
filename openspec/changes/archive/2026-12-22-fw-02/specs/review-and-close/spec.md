# Spec Delta

## ADDED Requirements

### Requirement: Evidencia efectiva de suites
El gate SHALL exigir resultados estructurados suficientes de cada suite para la candidata y la política actuales antes de permitir aceptación o cierre.

#### Scenario: Evidencia histórica sin resultados
- **WHEN** una suite figura como superada pero su registro carece de resultados efectivos válidos
- **THEN** el gate bloquea y requiere repetir la comprobación

#### Scenario: Política o candidata modificada
- **WHEN** los resultados corresponden a otra candidata, comando o política de omisiones
- **THEN** el gate bloquea hasta obtener evidencia vigente

#### Scenario: Omisión obligatoria o suite sin ejecución
- **WHEN** los resultados indican una omisión obligatoria o ninguna prueba efectiva superada
- **THEN** el gate bloquea aunque el registro indique éxito

#### Scenario: Comprobación genérica vigente
- **WHEN** un comando genérico termina correctamente para la candidata actual
- **THEN** el gate conserva su criterio de aceptación por código de salida
