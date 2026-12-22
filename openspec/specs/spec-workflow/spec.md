# spec-workflow Specification

## Purpose
Permite preparar cambios de software con alcance explícito y tareas vinculadas a requisitos verificables.

## Requirements

### Requirement: Selección del cambio
El framework SHALL identificar el cambio pertinente antes de seleccionar una fase.

#### Scenario: Varios cambios pertinentes
- **WHEN** la petición corresponde a varios cambios activos
- **THEN** el framework presenta sus nombres y solicita elegir uno

### Requirement: Alcance aprobado
El framework SHALL conservar la decisión de alcance antes de preparar la implementación.

#### Scenario: Continuación inequívoca
- **WHEN** la persona indica continuar desde un alcance presentado
- **THEN** el framework registra la decisión y prepara el plan correspondiente

### Requirement: Tareas verificables
El framework SHALL relacionar las tareas de implementación con requisitos y escenarios observables.

#### Scenario: Plan preparado
- **WHEN** el alcance aprobado se convierte en un plan OpenSpec
- **THEN** cada tarea identifica el requisito o escenario y su forma de verificación
