## ADDED Requirements

### Requirement: Adaptaciones propias del proyecto

El framework SHALL instruir a los proyectos consumidores para que mantengan las personalizaciones fuera de los componentes distribuidos y para que canalicen las mejoras generales al repositorio de origen.

#### Scenario: Instrucciones distribuidas

- **WHEN** se incorpora o actualiza el framework en un proyecto consumidor
- **THEN** las skills distribuidas de SDLC, implementación y sync contienen la instrucción de conservar las personalizaciones fuera de las rutas gestionadas y explican el riesgo de modificar las skills del framework

#### Scenario: Adaptación local duradera

- **WHEN** el proyecto registra su adaptación en AGENTS.md o en una skill propia ajena al inventario y se actualizan las skills del framework
- **THEN** la adaptación local se conserva y se reciben las instrucciones actualizadas
