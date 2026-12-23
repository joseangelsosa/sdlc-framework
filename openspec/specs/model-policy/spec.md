# model-policy Specification

## Purpose
Define los modelos permitidos para Codex y sus agentes, y conserva los criterios y plazos de revisión para controlar el coste.

## Requirements

### Requirement: Selección de modelos
El framework SHALL definir los modelos permitidos y asignarlos a la sesión principal y a los perfiles de agentes. La política vigente SHALL excluir Astra.

#### Scenario: Configuración permitida
- **WHEN** la sesión y los perfiles del proyecto coinciden con la política
- **THEN** la comprobación acepta la configuración

#### Scenario: Modelo no permitido
- **WHEN** un perfil o una solicitud usa un modelo ajeno a la política
- **THEN** el framework señala el incumplimiento y bloquea esa solicitud registrada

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
