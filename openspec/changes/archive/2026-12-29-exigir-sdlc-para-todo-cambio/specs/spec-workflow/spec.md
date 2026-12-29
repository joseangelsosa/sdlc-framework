## ADDED Requirements

### Requirement: Uso obligatorio del flujo SDLC
El framework SHALL dirigir todo cambio del proyecto mediante OpenSpec y las fases SDLC, con registro de decisiones y evidencias. El tamaño, la importancia aparente y el tipo de archivo SHALL NOT justificar una omisión unilateral.

#### Scenario: Cambio pequeño
- **WHEN** la petición modifica una línea de código, documentación o configuración
- **THEN** la sesión inicia o retoma el flujo SDLC y registra el cambio con el detalle proporcional a su alcance

#### Scenario: Excepción propuesta
- **WHEN** la sesión considera innecesario aplicar el flujo a un cambio concreto
- **THEN** presenta el alcance y la omisión propuesta y espera autorización expresa antes de omitirlo

#### Scenario: Autorización registrada
- **WHEN** la persona autoriza expresamente la excepción concreta
- **THEN** la sesión registra la decisión, su alcance y motivo en .sdlc y limita la omisión a ese cambio

#### Scenario: Sin autorización
- **WHEN** no hay autorización expresa o la respuesta es ambigua
- **THEN** la sesión mantiene el flujo obligatorio y no trata el silencio como permiso
