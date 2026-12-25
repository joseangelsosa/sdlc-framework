# model-policy Specification

## Purpose
Define los modelos permitidos para Codex y sus agentes, y conserva los criterios y plazos de revisión para controlar el coste.

## Requirements

### Requirement: Selección de modelos

El framework SHALL recomendar modelos por perfil y permitir que cada proyecto elija las asignaciones de la sesión principal y los agentes del framework dentro del catálogo de la política vigente. La política SHALL excluir Astra.

#### Scenario: Configuración permitida

- **WHEN** el proyecto autoriza asignaciones permitidas
- **THEN** sync configura los perfiles Codex y la comprobación acepta la asignación del proyecto

#### Scenario: Modelo no permitido

- **WHEN** un valor elegido o una solicitud usa un modelo no permitido o distinto de la asignación aplicable
- **THEN** la comprobación o el plan rechaza el valor e identifica el perfil

### Requirement: Revisión de la política
La política SHALL conservar la fecha de revisión y el intervalo previsto. La revisión SHALL considerar disponibilidad, capacidad y coste.

#### Scenario: Revisión periódica
- **WHEN** vence el intervalo de revisión
- **THEN** el framework informa de que la política necesita revisión sin cambiar modelos automáticamente

### Requirement: Evidencia del modelo
El framework SHALL distinguir el modelo configurado, el solicitado y el efectivo cuando exista evidencia del entorno.

#### Scenario: Modelo efectivo desconocido
- **WHEN** solo se conoce el modelo configurado o solicitado
- **THEN** el registro mantiene el modelo efectivo sin verificar
