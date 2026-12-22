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
