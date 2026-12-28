## MODIFIED Requirements

### Requirement: Cuota restante al iniciar una especificación

El framework SHALL indicar en el primer mensaje funcional de una nueva especificación la cuota restante de las ventanas de cinco horas y semanal si Codex facilita los datos. SHALL incluir la fecha u hora local de reinicio de 5 h cuando exista una marca Unix futura en segundos que pueda convertirse a la zona horaria local del usuario. Identificará la zona usada. La cuota semanal SHALL conservar su formato sin hora de reinicio. No se guardarán datos de cuenta en el proyecto.

#### Scenario: Ventanas de cuota disponibles

- **WHEN** se abre una especificación nueva y Codex informa del consumo de las ventanas de cinco horas y semanal
- **THEN** el principal muestra el porcentaje restante de cada ventana en el primer mensaje funcional

#### Scenario: Reinicio de cinco horas disponible

- **WHEN** la ventana de 300 minutos incluye una marca de reinicio válida y se conoce la zona horaria local
- **THEN** el aviso añade la hora local de reinicio junto a las 5 h, identifica la zona, incluye la fecha si no es hoy y omite el reinicio semanal

#### Scenario: Reinicio sin dato válido

- **WHEN** falta la marca de reinicio de 5 h, tiene un tipo o rango inválido, ya pasó o no se puede determinar la zona local
- **THEN** el aviso conserva el porcentaje disponible y omite la hora de reinicio

#### Scenario: Reinicio disponible sin porcentaje

- **WHEN** la ventana de 300 minutos aporta un reinicio válido sin porcentaje de consumo y se conoce la zona horaria local
- **THEN** el aviso indica que el porcentaje no está disponible y muestra la hora de reinicio local

#### Scenario: Cuota parcial o no disponible

- **WHEN** falta el dato de alguna ventana o la herramienta de cuota no está disponible
- **THEN** el principal muestra los valores disponibles, identifica los ausentes y continúa la definición

#### Scenario: Reanudación de una especificación

- **WHEN** se retoma un cambio existente
- **THEN** el flujo ordinario de reanudación continúa sin un nuevo aviso de cuota de apertura
