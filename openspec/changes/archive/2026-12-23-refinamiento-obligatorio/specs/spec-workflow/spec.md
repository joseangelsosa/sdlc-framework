## ADDED Requirements

### Requirement: Presentación funcional obligatoria
El framework SHALL presentar la ficha funcional y solicitar su validación humana antes de implementar cada cambio.

#### Scenario: Petición aparentemente completa
- **WHEN** la petición parece suficiente y no hay dudas de negocio abiertas
- **THEN** el framework presenta la ficha y solicita aprobarla o corregirla

#### Scenario: Dudas de negocio
- **WHEN** el análisis identifica decisiones pendientes
- **THEN** el framework presenta opciones con recomendación fundamentada cuando proceda y admite respuestas libres

### Requirement: Evidencia de interacción funcional
El framework SHALL exigir un registro de la presentación y de la respuesta humana antes de autorizar la implementación.

#### Scenario: Validación ausente
- **WHEN** el registro contiene una ficha aprobada sin evidencia de la interacción funcional
- **THEN** la comprobación bloquea el avance y solicita presentar la ficha

#### Scenario: Corrección de la ficha
- **WHEN** la persona corrige la ficha durante la validación
- **THEN** el framework incorpora la corrección y solicita validar la versión resultante
