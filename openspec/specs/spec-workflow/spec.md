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

### Requirement: Análisis funcional
El framework SHALL elaborar una ficha funcional con objetivos, actores, reglas, datos, excepciones y criterios observables según corresponda al cambio.

#### Scenario: Petición incompleta
- **WHEN** la petición omite reglas necesarias y el código y OpenSpec no las aclaran
- **THEN** el framework identifica las dudas y su efecto sobre los escenarios

#### Scenario: Regla existente
- **WHEN** una regla se puede confirmar en las especificaciones o el código
- **THEN** el framework registra su fuente y evita preguntar por ella

### Requirement: Respuestas propuestas
El framework SHALL ofrecer opciones con una recomendación fundamentada cuando exista base para proponerla y permitir una respuesta libre en cada pregunta. La opción recomendada SHALL aparecer primero y terminar en ` (recomendado)` en el texto seleccionable del selector y en la conversación.

#### Scenario: Decisión de producto
- **WHEN** queda una decisión que corresponde a la persona y existe fundamento
- **THEN** la opción visible recomendada termina en ` (recomendado)`, se explica el motivo y se admite una respuesta diferente

#### Scenario: Sin fundamento suficiente
- **WHEN** no hay base para recomendar una opción
- **THEN** el framework explica la información que falta y presenta opciones sin marcar ninguna como recomendada

### Requirement: Rondas de refinamiento
El framework SHALL incorporar las respuestas a la ficha, registrar las decisiones y revisar las dudas que surjan antes de solicitar aprobación.

#### Scenario: Respuesta libre
- **WHEN** la persona aporta una regla diferente de las opciones
- **THEN** el framework actualiza los escenarios afectados y plantea las dudas nuevas que sean relevantes

### Requirement: Aprobación funcional vigente
El framework SHALL impedir la implementación mientras haya decisiones críticas pendientes o falte la aprobación humana de la ficha y los requisitos vigentes.

#### Scenario: Decisión crítica pendiente
- **WHEN** se intenta implementar con una decisión crítica abierta
- **THEN** el framework identifica el bloqueo y solicita resolverlo

#### Scenario: Requisitos modificados
- **WHEN** cambian la ficha o los requisitos después de la aprobación
- **THEN** el framework solicita validar la versión actual antes de implementar

#### Scenario: Versión aprobada
- **WHEN** la persona aprueba la versión vigente y no quedan decisiones críticas abiertas
- **THEN** el framework permite avanzar al hito autorizado y conserva la decisión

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
