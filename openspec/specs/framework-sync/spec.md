# framework-sync Specification

## Purpose
Permitir que los proyectos incorporen y mantengan componentes del framework con origen verificable y preservación de su contenido propio.

## Requirements

### Requirement: Inicialización distribuible

El framework SHALL permitir inicializar un proyecto con los componentes declarados distribuibles, incluida la skill sync, y registrar su origen exacto.

#### Scenario: Proyecto nuevo

- **WHEN** se autoriza inicializar un proyecto sin componentes previos
- **THEN** se incorporan las skills, agentes, herramientas y plantillas permitidos y se registra repositorio, versión y commit

#### Scenario: Disponibilidad inicial de sync

- **WHEN** un proyecto todavía no dispone de la skill
- **THEN** se proporciona un procedimiento de incorporación inicial que permite invocar sync desde Codex

### Requirement: Adopción de instalaciones anteriores

El framework SHALL identificar componentes existentes y contrastarlos con un commit de origen, incluso sin tag estable. SHALL conservar diferencias locales y registrar el origen solo cuando sea verificable.

#### Scenario: Copia anterior sin tag

- **WHEN** los componentes coinciden con el commit de origen indicado y este está disponible
- **THEN** se registra ese commit sin atribuirle una versión estable inexistente

#### Scenario: Origen incierto

- **WHEN** no se puede acreditar el origen o existen diferencias locales
- **THEN** se informa de las diferencias y se solicita resolverlas antes de registrar una adopción completa

### Requirement: Descubrimiento remoto

El framework SHALL identificar la mayor versión estable publicada mediante tags del repositorio Git de origen y resolverla a un commit exacto.

#### Scenario: Tags mezclados

- **WHEN** el remoto contiene versiones estables, prereleases y etiquetas ajenas
- **THEN** se selecciona la mayor versión estable según orden numérico

#### Scenario: Consulta fallida

- **WHEN** el remoto no está disponible o el tag no resuelve a un commit
- **THEN** se informa del error sin modificar la instalación

### Requirement: Instalación actualizada

El framework SHALL revisar las decisiones del proyecto aun cuando coincidan versión y commit. Cuando no haya configuración pendiente ni modificaciones autorizadas SHALL finalizar sin escrituras ni comparación completa de componentes.

#### Scenario: Coincidencia exacta

- **WHEN** la versión y configuración están completas y no se solicita editar
- **THEN** el plan informa que la instalación está al día sin escrituras

### Requirement: Plan y autorización

El framework SHALL presentar las novedades, los cambios y los conflictos antes de actualizar y SHALL exigir autorización expresa del plan concreto.

#### Scenario: Sin autorización

- **WHEN** existe una versión nueva y la persona no autoriza el plan
- **THEN** no se modifican archivos

#### Scenario: Plan obsoleto

- **WHEN** cambia el estado relevante tras presentar el plan
- **THEN** se detiene la aplicación y se presenta un plan actualizado

### Requirement: Protección de cambios locales

El framework SHALL detectar modificaciones locales y colisiones en rutas gestionadas antes de actualizar. SHALL preservar el contenido local hasta una resolución explícita.

#### Scenario: Archivo gestionado modificado

- **WHEN** una actualización afecta un archivo distinto de su origen registrado
- **THEN** se informa del conflicto y no se sobrescribe el archivo sin resolución explícita

#### Scenario: Ruta ocupada

- **WHEN** un nuevo componente coincide con un archivo local no gestionado
- **THEN** se informa de la colisión y se conserva el archivo

### Requirement: Preservación del proyecto

El framework SHALL limitar las escrituras a componentes autorizados, registro de instalación y valores confirmados de configuración SDLC. SHALL preservar el contenido propio y detectar conflictos.

#### Scenario: Actualización con datos propios

- **WHEN** el proyecto contiene código, instrucciones y datos SDLC propios
- **THEN** se preservan sus archivos y las claves de configuración ajenas a las respuestas

#### Scenario: Acciones externas

- **WHEN** se planifica o aplica una instalación o sync
- **THEN** no se activan hooks, instalan dependencias ni crean commits o publicaciones

### Requirement: Verificación de instalación

El framework SHALL verificar los componentes aplicados antes de registrar la nueva versión y SHALL informar de fallos sin declarar una instalación completa.

#### Scenario: Actualización correcta

- **WHEN** los componentes gestionados coinciden con el origen aprobado
- **THEN** se registra el repositorio, la versión, el commit y las huellas verificadas

#### Scenario: Fallo durante la aplicación

- **WHEN** una escritura o verificación falla
- **THEN** se conserva información suficiente para recuperar el estado y no se registra la nueva versión como instalada

### Requirement: Validación sobre proyectos existentes

El cambio SHALL demostrar el comportamiento sobre una copia aislada del estado de un proyecto existente.

#### Scenario: Adopción y sincronización de una instalación existente

- **WHEN** se inspecciona el proyecto y se reproduce su estado en una copia aislada
- **THEN** se verifica la adopción del origen anterior y la sincronización con preservación de sus archivos propios

### Requirement: Adaptaciones propias del proyecto

El framework SHALL instruir a los proyectos consumidores para que mantengan las personalizaciones fuera de los componentes distribuidos y para que canalicen las mejoras generales al repositorio de origen.

#### Scenario: Instrucciones distribuidas

- **WHEN** se incorpora o actualiza el framework en un proyecto consumidor
- **THEN** las skills distribuidas de SDLC, implementación y sync contienen la instrucción de conservar las personalizaciones fuera de las rutas gestionadas y explican el riesgo de modificar las skills del framework

#### Scenario: Adaptación local duradera

- **WHEN** el proyecto registra su adaptación en AGENTS.md o en una skill propia ajena al inventario y se actualizan las skills del framework
- **THEN** la adaptación local se conserva y se reciben las instrucciones actualizadas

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

### Requirement: Diagnóstico de acceso al origen
El framework SHALL distinguir fallos de resolución, acceso y conexión sin revelar datos sensibles. La entrada SDLC SHALL permitir un reintento de lectura mediante los permisos disponibles cuando se sospeche una restricción de red.

#### Scenario: Resolución restringida
- **WHEN** Git no puede resolver el origen y existe una instalación registrada
- **THEN** se conserva la instalación y se identifica la resolución como causa posible, sin afirmar que el servidor esté caído

#### Scenario: Reintento autorizado
- **WHEN** la consulta de lectura funciona con los permisos de red disponibles
- **THEN** se repite la comprobación normal respetando los controles de sync

#### Scenario: Acceso denegado
- **WHEN** Git informa de un fallo de autenticación o se deniega el permiso de red
- **THEN** no se exponen credenciales y se conserva la instalación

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

### Requirement: Autoría y licencia públicas

El repositorio SHALL identificar al creador en el README y distribuir el texto de la licencia MIT en LICENSE.

#### Scenario: Consultar autor y licencia
- **WHEN** una persona llega al final del README
- **THEN** encuentra el nombre y perfil del creador y un enlace al texto de la licencia MIT
