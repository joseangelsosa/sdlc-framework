## MODIFIED Requirements

### Requirement: Selección de modelos

El framework SHALL recomendar modelos por perfil y permitir que cada proyecto elija las asignaciones de la sesión principal y los agentes del framework dentro del catálogo de la política vigente. La política SHALL excluir Astra.

#### Scenario: Configuración permitida

- **WHEN** el proyecto autoriza asignaciones permitidas
- **THEN** sync configura los perfiles Codex y la comprobación acepta la asignación del proyecto

#### Scenario: Modelo no permitido

- **WHEN** un valor elegido o una solicitud usa un modelo no permitido o distinto de la asignación aplicable
- **THEN** la comprobación o el plan rechaza el valor e identifica el perfil
