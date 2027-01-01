# spec-workflow Specification

## Purpose
Permite preparar cambios de software con alcance explícito y tareas vinculadas a requisitos verificables.

## Requirements

### Requirement: Selección del cambio
El framework SHALL identificar el cambio pertinente antes de seleccionar una fase.

#### Scenario: Varios cambios pertinentes
- **WHEN** la petición corresponde a varios cambios activos
- **THEN** el framework presenta sus nombres y solicita elegir uno

### Requirement: Alcance aprobado
El framework SHALL conservar el alcance definido y las decisiones de negocio antes de preparar la implementación. La revisión funcional vigente autoriza el avance cuando no quedan dudas.

#### Scenario: Continuación inequívoca
- **WHEN** la persona indica continuar desde un alcance presentado
- **THEN** el framework registra la decisión y prepara el plan correspondiente

### Requirement: Tareas verificables
El framework SHALL relacionar las tareas de implementación con requisitos y escenarios observables.

#### Scenario: Plan preparado
- **WHEN** el alcance aprobado se convierte en un plan OpenSpec
- **THEN** cada tarea identifica el requisito o escenario y su forma de verificación

### Requirement: Análisis funcional
El framework SHALL elaborar una ficha funcional con objetivos, actores, reglas, datos, excepciones y criterios observables según corresponda al cambio.

#### Scenario: Petición incompleta
- **WHEN** la petición omite reglas necesarias y el código y OpenSpec no las aclaran
- **THEN** el framework identifica las dudas y su efecto sobre los escenarios

#### Scenario: Regla existente
- **WHEN** una regla se puede confirmar en las especificaciones o el código
- **THEN** el framework registra su fuente y evita preguntar por ella

### Requirement: Respuestas propuestas
El framework SHALL enviar las opciones al selector interactivo de Codex y permitir una respuesta libre desde el selector. La opción recomendada SHALL aparecer primero y terminar en ` (recomendado)` cuando exista fundamento.

#### Scenario: Decisión de producto
- **WHEN** queda una decisión que corresponde a la persona y existe fundamento
- **THEN** el selector muestra primero la opción recomendada con su motivo y permite una respuesta personalizada

#### Scenario: Sin fundamento suficiente
- **WHEN** no hay base para recomendar una opción
- **THEN** el selector muestra las opciones sin recomendación y permite texto libre

### Requirement: Rondas de refinamiento
El framework SHALL incorporar las respuestas a la ficha y los artefactos y revisar las dudas nuevas antes de construir.

#### Scenario: Respuesta libre
- **WHEN** la persona aporta una regla diferente de las opciones
- **THEN** el framework actualiza los escenarios afectados y plantea las dudas nuevas relevantes

### Requirement: Aprobación funcional vigente
El framework SHALL impedir la implementación mientras haya dudas funcionales pendientes o falte una revisión funcional vigente de los artefactos OpenSpec.

#### Scenario: Decisión crítica pendiente
- **WHEN** la revisión identifica una duda de negocio sin resolver
- **THEN** el framework pregunta a la persona y bloquea la construcción hasta incorporar la respuesta y revisar de nuevo

#### Scenario: Requisitos modificados
- **WHEN** cambian los artefactos o la ficha después de la revisión
- **THEN** el framework exige revisar la versión vigente antes de implementar

#### Scenario: Versión aprobada
- **WHEN** la revisión de los artefactos no encuentra dudas funcionales
- **THEN** el framework permite construir sin solicitar aprobación de la ficha

### Requirement: Presentación funcional obligatoria
El framework SHALL presentar las dudas funcionales pendientes antes de construir y permitir respuestas libres.

#### Scenario: Petición aparentemente completa
- **WHEN** la revisión funcional confirma que no quedan dudas
- **THEN** el framework registra la revisión y continúa al hito sin preguntas

#### Scenario: Dudas de negocio
- **WHEN** el análisis identifica decisiones pendientes
- **THEN** el framework presenta opciones con recomendación fundamentada cuando proceda y admite respuestas libres

### Requirement: Evidencia de interacción funcional
El framework SHALL conservar la evidencia de revisión funcional y las respuestas humanas cuando se formulen preguntas.

#### Scenario: Validación ausente
- **WHEN** falta evidencia de revisión vigente
- **THEN** la comprobación bloquea la construcción

#### Scenario: Corrección de la ficha
- **WHEN** la persona corrige una regla durante el refinamiento
- **THEN** el framework incorpora la corrección y vuelve a revisar los artefactos afectados

### Requirement: Preguntas interactivas en Codex
El framework SHALL presentar las opciones de las preguntas mediante el selector interactivo disponible en Codex y permitir una respuesta libre desde el mismo selector.

#### Scenario: Selección de una opción
- **WHEN** una duda funcional tiene opciones concretas y el selector está disponible
- **THEN** el framework envía las opciones al selector de Codex para que la persona elija con un clic

#### Scenario: Respuesta personalizada
- **WHEN** ninguna opción representa la decisión de la persona
- **THEN** el selector permite escribir una respuesta libre y el framework la registra

#### Scenario: Selector no disponible
- **WHEN** Codex no ofrece una herramienta de entrada interactiva en la sesión
- **THEN** el framework informa del bloqueo y espera a disponer del selector antes de continuar con el trabajo que depende de la respuesta

### Requirement: Clasificación semántica durante el ciclo

El framework SHALL usar SemVer para sus versiones y las de los proyectos que dirige. SHALL proponer el nivel según el impacto sobre el contrato público del proyecto y explicarlo con lenguaje comprensible.

#### Scenario: Propuesta durante definición

- **WHEN** se define un cambio con impacto valorable sobre el comportamiento publicado
- **THEN** la ficha registra major, minor o patch y describe qué podrá seguir usando la persona o la integración y qué tendrá que adaptar

#### Scenario: Compatibilidad comprobada

- **WHEN** se planifica y revisa una candidata
- **THEN** se comprueba el impacto con los escenarios, se actualiza la clasificación si varió y se documenta la adaptación necesaria en caso de incompatibilidad

#### Scenario: Traspaso para publicar

- **WHEN** se cierra un cambio aceptado
- **THEN** el resumen conserva el nivel y su motivo para la revisión de la siguiente versión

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

### Requirement: Uso obligatorio del flujo SDLC
El framework SHALL dirigir todo cambio del proyecto mediante OpenSpec y las fases SDLC, con registro de decisiones y evidencias. El tamaño, la importancia aparente y el tipo de archivo SHALL NOT justificar una omisión unilateral.

#### Scenario: Cambio pequeño
- **WHEN** la petición modifica una línea de código, documentación o configuración
- **THEN** la sesión inicia o retoma el flujo SDLC y registra el cambio con el detalle proporcional a su alcance

#### Scenario: Excepción propuesta
- **WHEN** la sesión considera innecesario aplicar el flujo a un cambio concreto
- **THEN** presenta el alcance y la omisión propuesta y espera autorización expresa antes de omitirlo

#### Scenario: Autorización registrada
- **WHEN** la persona autoriza expresamente la excepción concreta
- **THEN** la sesión registra la decisión, su alcance y motivo en .sdlc y limita la omisión a ese cambio

#### Scenario: Sin autorización
- **WHEN** no hay autorización expresa o la respuesta es ambigua
- **THEN** la sesión mantiene el flujo obligatorio y no trata el silencio como permiso

### Requirement: Operaciones locales de prueba

El framework SHALL permitir operaciones locales de arranque, parada, reinicio y pruebas sin especificación si no modifican archivos del proyecto. SHALL aplicar SDLC a cambios del proyecto, instaladores, infraestructura, flujos de despliegue y despliegues de producción.

#### Scenario: Arranque local de una aplicación existente
- **WHEN** la persona pide levantar el entorno local con comandos existentes y se confirma que no modifican archivos del proyecto
- **THEN** la sesión ejecuta la operación dentro de los permisos disponibles sin abrir un cambio OpenSpec

#### Scenario: Pruebas y reinicio locales
- **WHEN** la persona pide ejecutar pruebas existentes, parar o reiniciar servicios locales sin modificar archivos del proyecto
- **THEN** la sesión realiza la operación sin iniciar un ciclo SDLC y permite temporales aislados externos o en ubicaciones locales ignoradas destinadas a la prueba sin alterar datos preexistentes

#### Scenario: Defecto de arranque
- **WHEN** una prueba revela un defecto que requiere modificar archivos del proyecto
- **THEN** la sesión informa y aplica SDLC al cambio antes de corregirlo

#### Scenario: Instalador y producción
- **WHEN** la petición incluye implementar o modificar un instalador, infraestructura o un flujo de despliegue, o desplegar a producción
- **THEN** la sesión aplica SDLC y respeta la autorización específica para desplegar a producción

#### Scenario: Efectos inciertos
- **WHEN** no se puede determinar el destino o los efectos de una operación, o estos son potencialmente destructivos
- **THEN** la sesión aclara el alcance antes de ejecutarla
