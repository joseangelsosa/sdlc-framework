## MODIFIED Requirements

### Requirement: Respuestas propuestas
El framework SHALL ofrecer opciones con una recomendación fundamentada cuando exista base para proponerla y permitir una respuesta libre en cada pregunta. La opción recomendada SHALL aparecer primero y terminar en ` (recomendado)` en el texto seleccionable del selector y en la conversación.

#### Scenario: Decisión de producto
- **WHEN** queda una decisión que corresponde a la persona y existe fundamento
- **THEN** la opción visible recomendada termina en ` (recomendado)`, se explica el motivo y se admite una respuesta diferente

#### Scenario: Sin fundamento suficiente
- **WHEN** no hay base para recomendar una opción
- **THEN** el framework explica la información que falta y presenta opciones sin marcar ninguna como recomendada
