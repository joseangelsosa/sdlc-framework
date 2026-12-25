## MODIFIED Requirements

### Requirement: Instalación actualizada

El framework SHALL revisar las decisiones del proyecto aun cuando coincidan versión y commit. Cuando no haya configuración pendiente ni modificaciones autorizadas SHALL finalizar sin escrituras ni comparación completa de componentes.

#### Scenario: Coincidencia exacta

- **WHEN** la versión y configuración están completas y no se solicita editar
- **THEN** el plan informa que la instalación está al día sin escrituras

### Requirement: Preservación del proyecto

El framework SHALL limitar las escrituras a componentes autorizados, registro de instalación y valores confirmados de configuración SDLC. SHALL preservar el contenido propio y detectar conflictos.

#### Scenario: Actualización con datos propios

- **WHEN** el proyecto contiene código, instrucciones y datos SDLC propios
- **THEN** se preservan sus archivos y las claves de configuración ajenas a las respuestas

#### Scenario: Acciones externas

- **WHEN** se planifica o aplica una instalación o sync
- **THEN** no se activan hooks, instalan dependencias ni crean commits o publicaciones

## ADDED Requirements

### Requirement: Decisiones de configuración

El framework SHALL solicitar las decisiones ausentes o inválidas sobre política de patrones, ciclos, responsabilidades, comprobaciones, publicación opcional y modelos al inicializar o sincronizar. SHALL conservar valores válidos y permitir revisar las selecciones de modelos en cada sync.

#### Scenario: Instalación nueva con decisiones pendientes

- **WHEN** el proyecto se incorpora sin configuración
- **THEN** se devuelven preguntas concretas con recomendaciones disponibles y se impide aplicar un plan incompleto

#### Scenario: Migración de configuración parcial

- **WHEN** una instalación existente conserva decisiones válidas y le faltan otras
- **THEN** se solicitan solo las ausentes y las condicionales que correspondan

#### Scenario: Configuración autorizada

- **WHEN** se completan las respuestas y se autoriza la huella del plan
- **THEN** se verifican configuración y perfiles y se rechaza una aplicación si el plan caduca o choca con cambios locales
