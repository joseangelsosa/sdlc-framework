## ADDED Requirements

### Requirement: Actividad de agentes
El framework SHALL comunicar y registrar el inicio y fin de cada invocación de agente con su perfil y modelo solicitado. SHALL registrar el modelo efectivo solo cuando exista evidencia del entorno.

#### Scenario: Inicio de agente
- **WHEN** Codex inicia un agente especializado
- **THEN** la sesión comunica su actividad y registra el identificador de invocación, el perfil y el modelo solicitado disponible

#### Scenario: Modelo efectivo desconocido
- **WHEN** el entorno no proporciona evidencia del modelo efectivo
- **THEN** el registro indica que el modelo efectivo no está verificado

#### Scenario: Modelo diferente
- **WHEN** la evidencia del entorno identifica un modelo distinto del solicitado
- **THEN** el registro señala la diferencia para su revisión

#### Scenario: Fin de agente
- **WHEN** termina una invocación
- **THEN** el framework registra su estado y conserva el historial consultable del cambio
