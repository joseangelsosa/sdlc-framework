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

### Requirement: Capturas de interfaz para revisión desde el móvil

El framework SHALL ofrecer en el hilo de Codex un modo móvil activado por indicación explícita de la persona. En ese modo SHALL mostrar capturas de pantalla de la interfaz en ejecución a medida que se entregan vistas o estados con cambios visibles y registrar la evidencia junto al hito.

#### Scenario: Entrega parcial en modo móvil

- **WHEN** la persona ha indicado que trabaja desde el móvil en el hilo y una vista o estado con cambios visibles está disponible para probar
- **THEN** Codex obtiene capturas reales de los cambios visibles, las muestra en la entrega parcial y registra su referencia y la vista o estado en el resumen del cambio

#### Scenario: Nueva entrega con cambios visibles

- **WHEN** en modo móvil una entrega posterior modifica de forma visible una vista ya mostrada
- **THEN** Codex muestra y registra una captura actualizada

#### Scenario: Escritorio o cliente desconocido

- **WHEN** la persona indica que trabaja desde escritorio o el hilo carece de una indicación explícita vigente de modo móvil
- **THEN** Codex omite las capturas del flujo y explica cómo probar la interfaz si hay cambios visibles disponibles

#### Scenario: Cambio sin interfaz

- **WHEN** la entrega carece de cambios visibles en la interfaz
- **THEN** Codex omite las capturas incluso en modo móvil

#### Scenario: Captura no disponible

- **WHEN** el modo móvil está activo pero el proyecto o la sesión impiden obtener o mostrar la captura
- **THEN** Codex identifica y registra la limitación y facilita los pasos de revisión disponibles

#### Scenario: Revisión de la candidata

- **WHEN** se presenta la candidata para aceptación
- **THEN** las capturas actúan como evidencia visual complementaria y siguen siendo exigibles las comprobaciones y la aceptación humana
