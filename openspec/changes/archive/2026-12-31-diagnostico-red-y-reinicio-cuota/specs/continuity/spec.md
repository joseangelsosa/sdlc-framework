## ADDED Requirements

### Requirement: Reinicio de cuota visible
El framework SHALL mostrar el reinicio de 5 h cuando exista una marca Unix futura convertible y una zona local válida, aun si falta el porcentaje.

#### Scenario: Reinicio válido
- **WHEN** la ventana de 300 minutos incluye una marca futura y se conoce la zona
- **THEN** se muestra la hora local y la fecha si corresponde a otro día

#### Scenario: Reinicio no disponible
- **WHEN** la marca es inválida o pasada, o se desconoce la zona
- **THEN** se omite la hora y se conservan los porcentajes disponibles
