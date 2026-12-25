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
