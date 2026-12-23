# continuity Specification

## Purpose
Recupera el estado local de un cambio y conserva los efectos pendientes para su conciliación.

## Requirements

### Requirement: Recuperación desde archivos
El framework SHALL recuperar el resumen, las comprobaciones y el presupuesto desde el proyecto.

#### Scenario: Nueva sesión
- **WHEN** se retoma un cambio identificado
- **THEN** se presentan los registros guardados y las decisiones pendientes

### Requirement: Ejecución incierta
El framework SHALL detener nuevas comprobaciones y el cierre cuando exista una ejecución sin resultado confirmado.

#### Scenario: Interrupción
- **WHEN** queda una comprobación iniciada sin resultado registrado
- **THEN** se requiere conciliar sus efectos antes de repetirla o cerrar

#### Scenario: Conciliación
- **WHEN** la persona confirma los efectos y su decisión
- **THEN** se conserva la conciliación y se habilita el siguiente paso aplicable

### Requirement: Hooks opcionales
El framework SHALL mantener desactivados los hooks hasta su habilitación autorizada.

#### Scenario: Plantilla local
- **WHEN** se consulta la plantilla del framework
- **THEN** se puede revisar su configuración sin activar eventos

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
