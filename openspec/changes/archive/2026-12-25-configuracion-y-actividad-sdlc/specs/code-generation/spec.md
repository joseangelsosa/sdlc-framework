## ADDED Requirements

### Requirement: Patrones de diseño por proyecto

El framework SHALL aplicar la decisión del proyecto a la planificación, implementación y revisión de cambios.

#### Scenario: Patrones habilitados

- **WHEN** el proyecto exige patrones de diseño
- **THEN** OpenSpec identifica los patrones aplicables y revisión comprueba sus responsabilidades y su cumplimiento

#### Scenario: Patrones deshabilitados

- **WHEN** el proyecto deshabilita la exigencia de patrones
- **THEN** el flujo evita imponer un patrón general y respeta los requisitos vigentes o concilia discrepancias antes de implementar

## MODIFIED Requirements

### Requirement: Correcciones limitadas

El framework SHALL conservar y aplicar el presupuesto compartido configurable. La recomendación inicial SHALL ser dos ciclos.

#### Scenario: Fallo corregible

- **WHEN** falla una prueba atribuible al cambio y queda presupuesto según la elección del proyecto
- **THEN** se permite corregir dentro del alcance y se registra el ciclo consumido

#### Scenario: Presupuesto agotado

- **WHEN** se alcanza el límite configurado de correcciones
- **THEN** se presentan los pendientes sin iniciar otra corrección
