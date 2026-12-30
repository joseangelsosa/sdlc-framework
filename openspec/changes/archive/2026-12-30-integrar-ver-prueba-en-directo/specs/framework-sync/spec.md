## ADDED Requirements

### Requirement: Actualización de la skill opcional
El framework SHALL informar las versiones anterior y nueva y las rutas afectadas en el plan y en el aviso de actualización automática, respetando la selección y las modificaciones locales.

#### Scenario: Nueva entrega con visor activo
- **WHEN** una entrega del framework incluye una versión posterior de la skill activa y sin cambios locales
- **THEN** el plan identifica ambas versiones y la ruta; la aplicación autorizada de sync instala la copia verificada

#### Scenario: Nueva entrega sin activación
- **WHEN** cambia la versión incluida y el consumidor no activó la skill
- **THEN** se informan las versiones anterior y nueva cuando se conocen, la ruta y el estado deshabilitado sin instalar la skill

#### Scenario: Instalación manual o modificada
- **WHEN** la ruta activa está ocupada sin registro o difiere de su huella registrada
- **THEN** se bloquea cualquier sobrescritura o retirada y se explica cómo conservar y resolver el contenido local

#### Scenario: Migración desde v1.11.0
- **WHEN** el sync anterior instala una entrega con el módulo fijado
- **THEN** acepta el manifiesto y la siguiente ejecución de sync o ensure con la utilidad nueva instala la skill por defecto

#### Scenario: Plan obsoleto
- **WHEN** cambia la selección, la procedencia o el archivo local después del plan
- **THEN** se rechaza la aplicación y se solicita un plan nuevo

#### Scenario: Copia manual sin activación
- **WHEN** existe una skill manual y el proyecto no ha activado la gestión
- **THEN** se conserva y no bloquea la actualización del framework

#### Scenario: Versión nueva con bytes iguales
- **WHEN** una entrega cambia la versión fijada sin cambiar los bytes de la skill
- **THEN** se informa de ambas versiones y la ruta sin reescribir el archivo
