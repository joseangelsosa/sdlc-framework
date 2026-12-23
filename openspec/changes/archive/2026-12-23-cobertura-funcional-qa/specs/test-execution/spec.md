## ADDED Requirements

### Requirement: Cobertura del refinamiento
El framework SHALL derivar pruebas de los escenarios OpenSpec y las decisiones críticas de la ficha aprobada, incluyendo casos positivos, negativos y excepciones pertinentes.

#### Scenario: Regla funcional aprobada
- **WHEN** una decisión crítica define un comportamiento
- **THEN** la matriz de cobertura relaciona la decisión con escenarios y pruebas identificables

#### Scenario: Excepción funcional
- **WHEN** la ficha describe una excepción aplicable
- **THEN** QA identifica el escenario y la prueba que comprueba su resultado

### Requirement: Evidencia de escenarios
El framework SHALL relacionar cada escenario del cambio con identificadores de pruebas efectivamente superadas en la candidata actual.

#### Scenario: Prueba superada
- **WHEN** un escenario tiene una prueba identificada y superada en una suite vigente
- **THEN** la evidencia acredita ese vínculo

#### Scenario: Prueba ausente u omitida
- **WHEN** una prueba vinculada no existe, se omite o pertenece a otra candidata
- **THEN** la cobertura permanece pendiente
