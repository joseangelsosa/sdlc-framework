## ADDED Requirements

### Requirement: Explicación del incremento de versión

El framework SHALL comunicar con palabras sencillas el efecto de la versión estable propuesta y SHALL evaluar el impacto de todos los cambios que entrarán en el tag. Los niveles numéricos SHALL seguir SemVer. Una publicación estable SHALL seguir requiriendo autorización.

#### Scenario: Cambios combinados

- **WHEN** los cambios incluidos desde la última versión publicada tienen distinto impacto
- **THEN** se propone el nivel mayor aplicable y se muestran la versión anterior, la propuesta y su razón

#### Scenario: Actualización de un consumidor

- **WHEN** sync presenta una versión estable posterior
- **THEN** explica qué indica el nivel y presenta las instrucciones de adaptación disponibles antes de pedir autorización
