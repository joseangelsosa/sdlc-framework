# code-generation Specification

## Purpose
Genera código y pruebas para un hito especificado y conserva resultados asociados a la versión comprobada.

## Requirements

### Requirement: Implementación del hito autorizado
El framework SHALL relacionar el código y las pruebas con los requisitos y escenarios del hito autorizado.

#### Scenario: Hito autorizado
- **WHEN** la persona indica continuar desde un hito identificado
- **THEN** Codex implementa sus tareas y añade pruebas de los escenarios sin ampliar el alcance

#### Scenario: Alcance cambiado
- **WHEN** el trabajo requiere cambiar los requisitos aprobados
- **THEN** Codex presenta el alcance actualizado antes de continuar

### Requirement: Comprobaciones vinculadas
El framework SHALL registrar los comandos, resultados y candidata de las comprobaciones configuradas.

#### Scenario: Candidata modificada
- **WHEN** el contenido candidato cambia durante una comprobación
- **THEN** la comprobación no se considera superada

### Requirement: Correcciones limitadas

El framework SHALL conservar y aplicar el presupuesto compartido configurable. La recomendación inicial SHALL ser dos ciclos.

#### Scenario: Fallo corregible

- **WHEN** falla una prueba atribuible al cambio y queda presupuesto según la elección del proyecto
- **THEN** se permite corregir dentro del alcance y se registra el ciclo consumido

#### Scenario: Presupuesto agotado

- **WHEN** se alcanza el límite configurado de correcciones
- **THEN** se presentan los pendientes sin iniciar otra corrección

### Requirement: Patrones de diseño por proyecto

El framework SHALL aplicar la decisión del proyecto a la planificación, implementación y revisión de cambios.

#### Scenario: Patrones habilitados

- **WHEN** el proyecto exige patrones de diseño
- **THEN** OpenSpec identifica los patrones aplicables y revisión comprueba sus responsabilidades y su cumplimiento

#### Scenario: Patrones deshabilitados

- **WHEN** el proyecto deshabilita la exigencia de patrones
- **THEN** el flujo evita imponer un patrón general y respeta los requisitos vigentes o concilia discrepancias antes de implementar
