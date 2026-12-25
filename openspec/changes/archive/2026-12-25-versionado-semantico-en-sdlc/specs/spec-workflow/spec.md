## ADDED Requirements

### Requirement: Clasificación semántica durante el ciclo

El framework SHALL usar SemVer para sus versiones y las de los proyectos que dirige. SHALL proponer el nivel según el impacto sobre el contrato público del proyecto y explicarlo con lenguaje comprensible.

#### Scenario: Propuesta durante definición

- **WHEN** se define un cambio con impacto valorable sobre el comportamiento publicado
- **THEN** la ficha registra major, minor o patch y describe qué podrá seguir usando la persona o la integración y qué tendrá que adaptar

#### Scenario: Compatibilidad comprobada

- **WHEN** se planifica y revisa una candidata
- **THEN** se comprueba el impacto con los escenarios, se actualiza la clasificación si varió y se documenta la adaptación necesaria en caso de incompatibilidad

#### Scenario: Traspaso para publicar

- **WHEN** se cierra un cambio aceptado
- **THEN** el resumen conserva el nivel y su motivo para la revisión de la siguiente versión
