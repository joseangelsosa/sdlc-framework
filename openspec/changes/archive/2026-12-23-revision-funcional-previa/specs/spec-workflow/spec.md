## MODIFIED Requirements

### Requirement: Aprobación funcional vigente
El framework SHALL impedir la implementación mientras haya dudas funcionales pendientes o falte una revisión funcional vigente de los artefactos OpenSpec.

#### Scenario: Decisión crítica pendiente
- **WHEN** la revisión identifica una duda de negocio sin resolver
- **THEN** el framework pregunta a la persona y bloquea la construcción hasta incorporar la respuesta y revisar de nuevo

#### Scenario: Requisitos modificados
- **WHEN** cambian los artefactos o la ficha después de la revisión
- **THEN** el framework exige revisar la versión vigente antes de implementar

#### Scenario: Versión aprobada
- **WHEN** la revisión de los artefactos no encuentra dudas funcionales
- **THEN** el framework permite construir sin solicitar aprobación de la ficha

### Requirement: Presentación funcional obligatoria
El framework SHALL presentar las dudas funcionales pendientes antes de construir y permitir respuestas libres.

#### Scenario: Petición aparentemente completa
- **WHEN** la revisión funcional confirma que no quedan dudas
- **THEN** el framework registra la revisión y continúa al hito sin preguntas

#### Scenario: Dudas de negocio
- **WHEN** el análisis identifica decisiones pendientes
- **THEN** el framework presenta opciones con recomendación fundamentada cuando proceda y admite respuestas libres

### Requirement: Evidencia de interacción funcional
El framework SHALL conservar la evidencia de revisión funcional y las respuestas humanas cuando se formulen preguntas.

#### Scenario: Validación ausente
- **WHEN** falta evidencia de revisión vigente
- **THEN** la comprobación bloquea la construcción

#### Scenario: Corrección de la ficha
- **WHEN** la persona corrige una regla durante el refinamiento
- **THEN** el framework incorpora la corrección y vuelve a revisar los artefactos afectados

### Requirement: Alcance aprobado
El framework SHALL conservar el alcance definido y las decisiones de negocio antes de preparar la implementación. La revisión funcional vigente autoriza el avance cuando no quedan dudas.

#### Scenario: Continuación inequívoca
- **WHEN** la persona indica continuar desde un alcance presentado
- **THEN** el framework registra la decisión y prepara el plan correspondiente

### Requirement: Rondas de refinamiento
El framework SHALL incorporar las respuestas a la ficha y los artefactos y revisar las dudas nuevas antes de construir.

#### Scenario: Respuesta libre
- **WHEN** la persona aporta una regla diferente de las opciones
- **THEN** el framework actualiza los escenarios afectados y plantea las dudas nuevas relevantes

### Requirement: Respuestas propuestas
El framework SHALL enviar las opciones al selector interactivo de Codex y permitir una respuesta libre desde el selector. La opción recomendada SHALL aparecer primero y terminar en ` (recomendado)` cuando exista fundamento.

#### Scenario: Decisión de producto
- **WHEN** queda una decisión que corresponde a la persona y existe fundamento
- **THEN** el selector muestra primero la opción recomendada con su motivo y permite una respuesta personalizada

#### Scenario: Sin fundamento suficiente
- **WHEN** no hay base para recomendar una opción
- **THEN** el selector muestra las opciones sin recomendación y permite texto libre

## ADDED Requirements

### Requirement: Preguntas interactivas en Codex
El framework SHALL presentar las opciones de las preguntas mediante el selector interactivo disponible en Codex y permitir una respuesta libre desde el mismo selector.

#### Scenario: Selección de una opción
- **WHEN** una duda funcional tiene opciones concretas y el selector está disponible
- **THEN** el framework envía las opciones al selector de Codex para que la persona elija con un clic

#### Scenario: Respuesta personalizada
- **WHEN** ninguna opción representa la decisión de la persona
- **THEN** el selector permite escribir una respuesta libre y el framework la registra

#### Scenario: Selector no disponible
- **WHEN** Codex no ofrece una herramienta de entrada interactiva en la sesión
- **THEN** el framework informa del bloqueo y espera a disponer del selector antes de continuar con el trabajo que depende de la respuesta
