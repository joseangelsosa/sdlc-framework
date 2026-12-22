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
