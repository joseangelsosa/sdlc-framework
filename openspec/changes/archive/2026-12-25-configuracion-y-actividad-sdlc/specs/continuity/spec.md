## MODIFIED Requirements

### Requirement: Actividad de agentes

El framework SHALL comunicar en la conversación y registrar la actividad desde definición para la sesión principal y desde el inicio para cada agente especializado. SHALL distinguir modelo configurado, solicitado y efectivo.

#### Scenario: Primera fase funcional

- **WHEN** comienza definición incluso antes de crear OpenSpec
- **THEN** se identifica agente, fase y modelo configurado o conocido, se indica si el modelo efectivo está verificado y se registra la actividad en cuanto exista el cambio

#### Scenario: Inicio de agente

- **WHEN** Codex inicia un agente especializado
- **THEN** anuncia agente, tarea y modelo solicitado o heredado y registra la invocación con su identificador cuando esté disponible

#### Scenario: Modelo diferente

- **WHEN** los metadatos de ejecución acreditan un modelo para la invocación
- **THEN** se registra ese modelo y se señalan diferencias con la configuración

#### Scenario: Modelo efectivo desconocido

- **WHEN** faltan metadatos suficientes
- **THEN** el aviso y el registro dejan el modelo efectivo sin verificar

#### Scenario: Fin de agente

- **WHEN** acaba la fase o invocación
- **THEN** se comunica y registra su resultado vinculándolo al inicio
