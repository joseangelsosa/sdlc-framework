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

El framework SHALL comunicar y registrar la actividad principal y especializada desde su inicio. SHALL conservar los modelos configurado, solicitado y efectivo según la evidencia disponible. Los avisos habituales omiten la falta de verificación y comunican diferencias acreditadas con el modelo configurado o solicitado, o con la política si ambos faltan.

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
