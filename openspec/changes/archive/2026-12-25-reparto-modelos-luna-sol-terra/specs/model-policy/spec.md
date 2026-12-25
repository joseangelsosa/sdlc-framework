## ADDED Requirements

### Requirement: Reparto recomendado para coordinación y análisis

El framework SHALL recomendar Luna para el principal, Terra para análisis habitual y revisión técnica y Sol para el análisis funcional crítico y QA.

#### Scenario: Selección del perfil por responsabilidad

- **WHEN** el principal coordina o implementa un hito, o necesita apoyo habitual de análisis, análisis funcional crítico o QA
- **THEN** usa o selecciona el perfil de esa responsabilidad, sujeto a las asignaciones del proyecto y a la validación del modelo

#### Scenario: Consumidor con asignaciones existentes

- **WHEN** un proyecto actualiza con sync y ya tiene modelos permitidos configurados
- **THEN** sync conserva esas elecciones y solicita la asignación del nuevo perfil si está pendiente
