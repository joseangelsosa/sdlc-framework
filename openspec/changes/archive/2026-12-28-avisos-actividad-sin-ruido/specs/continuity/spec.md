## MODIFIED Requirements

### Requirement: Actividad de agentes

El framework SHALL comunicar y registrar la actividad desde definición para la sesión principal y desde el inicio para cada agente especializado. SHALL distinguir modelo configurado, solicitado y efectivo en el registro técnico. Los avisos habituales SHALL omitir la falta de verificación del modelo y comunicar las discrepancias acreditadas con cualquiera de los modelos de referencia. El registro técnico SHALL conservar el modelo configurado, solicitado y efectivo según la evidencia disponible. Se compara el modelo efectivo con el configurado y el solicitado cuando consten, o con la asignación de política si ambos faltan.

#### Scenario: Primera fase funcional

- **WHEN** comienza definición incluso antes de crear OpenSpec
- **THEN** el aviso muestra solo la fase en curso sin advertir de la falta de evidencia del modelo, se conserva el agente y el modelo configurado en los datos técnicos y se registra la actividad en cuanto exista el cambio

#### Scenario: Inicio de agente

- **WHEN** Codex inicia un agente especializado
- **THEN** se comunica su agente, tarea y modelo solicitado o heredado y se registra la invocación con el identificador del entorno cuando esté disponible

#### Scenario: Modelo diferente

- **WHEN** los metadatos de ejecución acreditan una diferencia con cualquiera de los modelos de referencia
- **THEN** se registra ese modelo y se comunica toda diferencia con cualquiera de los modelos de referencia

#### Scenario: Modelo efectivo desconocido

- **WHEN** faltan metadatos suficientes
- **THEN** el registro mantiene el modelo efectivo sin verificar y el aviso habitual omite ese estado

#### Scenario: Fin de agente

- **WHEN** acaba la fase o invocación
- **THEN** se comunica y registra su resultado vinculándolo al inicio
