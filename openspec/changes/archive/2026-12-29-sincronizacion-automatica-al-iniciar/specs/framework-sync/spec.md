## ADDED Requirements

### Requirement: Sincronización automática al iniciar SDLC

El framework SHALL comprobar la versión estable al iniciar la primera skill SDLC de una tarea y SHALL aplicar un plan completo sin conflictos ni preguntas pendientes usando el origen registrado. SHALL conservar versión, commit y huellas en el registro de instalación.

#### Scenario: Versión nueva
- **WHEN** existe una versión estable posterior y el plan no tiene conflictos ni preguntas
- **THEN** se aplica el plan, se actualiza el registro y se vuelven a leer las instrucciones antes de continuar

#### Scenario: Versión actual
- **WHEN** el registro coincide con la versión estable y la configuración está completa
- **THEN** se informa de la versión sin escribir archivos

#### Scenario: Instalación sin registro
- **WHEN** la instalación puede verificarse contra la versión estable y su configuración está completa
- **THEN** se crea el registro mediante el plan verificado

#### Scenario: Conflicto o configuración pendiente
- **WHEN** el plan detecta modificaciones locales en conflicto o preguntas pendientes
- **THEN** se conserva la instalación y se indica la resolución necesaria

#### Scenario: Origen no disponible
- **WHEN** falla la consulta remota
- **THEN** se conserva la instalación y se informa de la falta de verificación, pudiendo continuar si hay un registro válido

#### Scenario: Repositorio de origen
- **WHEN** la configuración identifica el proyecto como repositorio de desarrollo del framework
- **THEN** se conserva el árbol de desarrollo sin instalar sobre él una versión publicada
