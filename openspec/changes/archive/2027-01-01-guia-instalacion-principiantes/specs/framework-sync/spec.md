## ADDED Requirements

### Requirement: Guía inicial de herramientas

El framework SHALL ofrecer instrucciones en español para preparar Git, Python y OpenSpec desde una terminal en Windows, macOS y Linux, con comandos de verificación y fuentes oficiales dentro de una sección desplegable del README.

#### Scenario: Primera terminal
- **WHEN** una persona sin experiencia abre la guía
- **THEN** encuentra cómo abrir la terminal de su sistema, pegar comandos y reconocer el resultado

#### Scenario: Instalación por sistema
- **WHEN** falta alguna herramienta
- **THEN** la guía muestra los pasos de instalación correspondientes y las versiones necesarias

#### Scenario: Error inicial
- **WHEN** un comando no se reconoce o la versión es insuficiente
- **THEN** la guía explica cómo reabrir la terminal, comprobar la versión y buscar ayuda sin modificar datos del proyecto

#### Scenario: Continuación en Windows
- **WHEN** la persona termina en PowerShell
- **THEN** encuentra comandos compatibles para continuar con la incorporación

### Requirement: Consulta natural de instalación

La skill sync SHALL reconocer preguntas sobre la presencia y versión del framework. Las skills SDLC SHALL reconocer peticiones de cambios expresadas en lenguaje natural sin exigir su invocación explícita.

#### Scenario: Consulta de instalación
- **WHEN** la persona pregunta si el framework está instalado en el proyecto
- **THEN** la sesión usa sync para comprobar el registro y las huellas locales disponibles e informa del estado sin modificar archivos

#### Scenario: Framework ausente
- **WHEN** la consulta no encuentra una instalación verificable
- **THEN** la sesión explica el estado y la incorporación disponible sin instalar automáticamente

#### Scenario: Petición de cambio natural
- **WHEN** la persona describe una necesidad de cambio sin nombrar una skill
- **THEN** la sesión selecciona el flujo SDLC pertinente

#### Scenario: Consulta sin conexión
- **WHEN** la persona pregunta por la instalación sin acceso al origen remoto
- **THEN** la sesión informa del registro y las huellas locales disponibles, indicando los límites de verificación sin actualizar
