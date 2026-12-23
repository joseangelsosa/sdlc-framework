# review-and-close Specification

## Purpose
Permite revisar una candidata y cerrar un cambio con evidencia y aceptación identificables.

## Requirements

### Requirement: Hallazgos bloqueantes
El framework SHALL impedir la aceptación mientras exista un hallazgo bloqueante abierto.

#### Scenario: Pruebas verdes con bloqueo
- **WHEN** las comprobaciones pasan y existe un hallazgo bloqueante abierto
- **THEN** la candidata no se ofrece como aceptable

### Requirement: Evidencia vigente
El framework SHALL exigir tareas completas y comprobaciones correctas de la candidata actual antes del cierre.

#### Scenario: Candidata modificada
- **WHEN** la candidata cambia después de las comprobaciones
- **THEN** se detiene el cierre hasta obtener revisión y comprobaciones vigentes

### Requirement: Aceptación vinculada
El framework SHALL registrar la aceptación expresa para la candidata presentada.

#### Scenario: Continuación desde aceptación
- **WHEN** la persona indica continuar tras la presentación de una candidata válida
- **THEN** se registra la decisión para esa candidata y se habilita el cierre

#### Scenario: Aceptación ausente
- **WHEN** no consta aceptación de la candidata actual
- **THEN** el cierre permanece pendiente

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

### Requirement: Revisión de cobertura funcional
El gate SHALL exigir una matriz completa de escenarios y decisiones críticas, evidencia de pruebas superadas y una revisión vinculada a la matriz y al refinamiento vigentes.

#### Scenario: Cobertura incompleta
- **WHEN** falta un escenario, una decisión crítica o su evidencia efectiva
- **THEN** el gate bloquea la aceptación e identifica la carencia

#### Scenario: Matriz modificada
- **WHEN** cambia la matriz o el refinamiento después de la revisión
- **THEN** el gate exige una revisión vigente antes de aceptar
