## ADDED Requirements

### Requirement: Cuota restante al iniciar una especificación

El framework SHALL indicar en el primer mensaje funcional de una nueva especificación la cuota restante de las ventanas de cinco horas y semanal si Codex facilita los datos.

#### Scenario: Ventanas de cuota disponibles

- **WHEN** se abre una especificación nueva y Codex informa del consumo de las ventanas de cinco horas y semanal
- **THEN** el principal muestra el porcentaje restante de cada ventana en el primer mensaje funcional

#### Scenario: Cuota parcial o no disponible

- **WHEN** falta el dato de alguna ventana o la herramienta de cuota no está disponible
- **THEN** el principal muestra los valores disponibles, identifica los ausentes y continúa la definición

#### Scenario: Reanudación de una especificación

- **WHEN** se retoma un cambio existente
- **THEN** el flujo ordinario de reanudación continúa sin un nuevo aviso de cuota de apertura
