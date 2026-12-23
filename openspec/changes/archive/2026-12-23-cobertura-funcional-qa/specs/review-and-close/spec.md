## ADDED Requirements

### Requirement: Revisión de cobertura funcional
El gate SHALL exigir una matriz completa de escenarios y decisiones críticas, evidencia de pruebas superadas y una revisión vinculada a la matriz y al refinamiento vigentes.

#### Scenario: Cobertura incompleta
- **WHEN** falta un escenario, una decisión crítica o su evidencia efectiva
- **THEN** el gate bloquea la aceptación e identifica la carencia

#### Scenario: Matriz modificada
- **WHEN** cambia la matriz o el refinamiento después de la revisión
- **THEN** el gate exige una revisión vigente antes de aceptar
