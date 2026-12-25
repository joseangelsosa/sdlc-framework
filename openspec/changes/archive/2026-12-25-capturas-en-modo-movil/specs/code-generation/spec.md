## ADDED Requirements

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
