# git-publication Specification

## Purpose
Permite publicar un proyecto cerrado en un remoto mediante un plan revisable y decisiones explícitas, con soporte de proveedores intercambiables.

## Requirements

### Requirement: Activación posterior al cierre
El framework SHALL ofrecer la publicación como fase opcional posterior al cierre y exigir una instrucción explícita para ejecutarla.

#### Scenario: Sin instrucción
- **WHEN** se cierra un cambio SDLC
- **THEN** no se crean repositorios, commits ni pushes automáticamente

#### Scenario: Proyecto sin cierre
- **WHEN** se solicita publicar sin acreditar el cierre SDLC
- **THEN** se informa del bloqueo sin modificar Git

### Requirement: Sugerencia y decisión local
Al cerrar un cambio, el framework SHALL sugerir la publicación opcional y explicar su destino previsto. SHALL conservar el repositorio en local si la persona rechaza o no confirma la publicación.

#### Scenario: Sin confirmación
- **WHEN** la persona rechaza la sugerencia o no responde
- **THEN** el framework conserva el repositorio local y no crea remotos ni ejecuta push

#### Scenario: Confirmación
- **WHEN** la persona confirma la publicación
- **THEN** el framework prepara el plan y ejecuta únicamente los efectos autorizados para ese destino

### Requirement: Autenticación y conexión
El framework SHALL comprobar la autenticación antes de publicar y guiar el inicio de sesión cuando falte. SHALL indicar cómo conectar GitHub con Codex cuando una operación requiera esa conexión y detenerse si no se completa.

#### Scenario: Sin autenticación
- **WHEN** la persona confirma publicar y gh no está autenticado
- **THEN** se ofrece iniciar sesión mediante gh y no se publica hasta verificar la autenticación

#### Scenario: Conexión Codex necesaria
- **WHEN** una operación requiere el conector GitHub de Codex y no está disponible
- **THEN** se solicita conectar la cuenta desde Codex y se conserva el repositorio local hasta completar la conexión

### Requirement: Configuración y nombre reproducible
El framework SHALL admitir proveedor, prefijo, nombre de proyecto, visibilidad, remoto y rama. Los valores predeterminados serán GitHub, framework-sdlc-, privado, origin y main. El nombre SHALL normalizarse a kebab-case y aplicar el prefijo una sola vez.

#### Scenario: Prefijo existente
- **WHEN** el proyecto se llama framework-sdlc-video-studio
- **THEN** el nombre resultante es framework-sdlc-video-studio

#### Scenario: Nombre con espacios
- **WHEN** el proyecto se llama Video Studio y usa el prefijo predeterminado
- **THEN** el nombre resultante es framework-sdlc-video-studio

### Requirement: Plan sin efectos
La utilidad SHALL inspeccionar Git y el proveedor y presentar archivos, exclusiones, destino, rama y acciones previstas sin modificar el repositorio ni el remoto. SHALL evitar exponer valores secretos en el plan.

#### Scenario: Archivos sensibles
- **WHEN** la inspección detecta secretos o temporales entre los archivos candidatos
- **THEN** propone excluirlos y requiere revisar la selección antes del commit

#### Scenario: Plan obsoleto
- **WHEN** cambia el estado relevante después de aprobar el plan
- **THEN** se detiene la ejecución y se solicita revisar un plan actualizado

### Requirement: Autorización de efectos
El flujo SHALL ejecutar únicamente las acciones autorizadas para el plan revisado y registrar sus resultados. SHALL crear un commit solo si hay cambios seleccionados y crear el repositorio privado si falta y su creación está autorizada.

#### Scenario: Sin cambios
- **WHEN** el árbol seleccionado coincide con el commit actual
- **THEN** se omite el commit y se informa de ello

#### Scenario: Destino inexistente
- **WHEN** no existe el repositorio y se autoriza su creación y publicación
- **THEN** se crea privado, se configura el remoto autorizado y se publica la rama sin force push

### Requirement: Seguridad del destino
El framework SHALL detenerse ante remoto incompatible, divergencia, autenticación insuficiente o resultado incierto. SHALL impedir force push.

#### Scenario: Remoto incompatible
- **WHEN** origin apunta a otro repositorio
- **THEN** se informa del conflicto sin sustituir el remoto

#### Scenario: Divergencia o falta de autenticación
- **WHEN** la rama diverge o el proveedor rechaza la autenticación
- **THEN** se detiene la operación y se informa del estado observado sin forzar ni reintentar efectos inciertos

### Requirement: Verificación de sincronización
El framework SHALL verificar que la referencia remota publicada coincide con el commit local previsto y comunicar cualquier fallo.

#### Scenario: Push completado
- **WHEN** el push termina y la referencia remota coincide con el commit previsto
- **THEN** se informa de la sincronización verificada

### Requirement: Proveedor intercambiable
El núcleo SHALL coordinar la publicación sin depender de GitHub y permitir adaptar las operaciones específicas del proveedor.

#### Scenario: Proveedor no disponible
- **WHEN** la configuración selecciona un proveedor sin adaptador
- **THEN** se informa del error sin efectuar cambios

### Requirement: Descubrimiento de versiones estables
El framework SHALL consultar los tags del remoto de publicación e identificar la mayor versión estable con formato vMAJOR.MINOR.PATCH y componentes numéricos válidos de SemVer. SHALL ignorar etiquetas ajenas al formato, prereleases y metadatos de compilación.

#### Scenario: Tags mezclados
- **WHEN** el remoto contiene v1.9.0, v1.10.0, v2.0.0-rc.1 y etiquetas ajenas
- **THEN** informa v1.10.0 como última versión estable publicada

#### Scenario: Sin versiones estables
- **WHEN** el remoto no contiene versiones estables
- **THEN** informa que no hay versión estable publicada y propone una versión inicial según la naturaleza del cambio

### Requirement: Propuesta semántica revisable
El framework SHALL proponer el siguiente incremento a partir de la última versión estable y de la naturaleza declarada o acreditada de los cambios. SHALL distinguir MAJOR para incompatibilidades, MINOR para funcionalidades compatibles y PATCH para correcciones compatibles. SHALL permitir al responsable aceptar o modificar la propuesta y validar que la versión elegida sea estable y superior a la publicada.

#### Scenario: Incrementos
- **WHEN** la versión actual es v1.4.2 y el cambio es incompatible, funcional compatible o correctivo compatible
- **THEN** propone respectivamente v2.0.0, v1.5.0 o v1.4.3

#### Scenario: Clasificación incierta
- **WHEN** la evidencia no permite clasificar el cambio
- **THEN** solicita al responsable la clasificación antes de proponer una versión

#### Scenario: Versión modificada
- **WHEN** el responsable elige una versión estable superior y disponible
- **THEN** el plan refleja la versión elegida y exige autorización para ese plan

### Requirement: Publicación estable opcional
El plan SHALL distinguir la publicación ordinaria de código de una publicación estable. SHALL crear y publicar un tag únicamente cuando el plan estable identifique el commit concreto y exista autorización explícita para la versión y el destino.

#### Scenario: Publicación ordinaria
- **WHEN** se autoriza publicar código sin versión estable
- **THEN** no se crea ni se envía ningún tag

#### Scenario: Versión autorizada
- **WHEN** se autoriza una versión disponible para un commit concreto aprobado y publicado
- **THEN** se crea el tag sobre ese commit y se publica en el remoto previsto

#### Scenario: Commit cambiado
- **WHEN** el commit destinado al tag cambia después de la aprobación
- **THEN** se detiene el etiquetado y se solicita revisar el plan actualizado

### Requirement: Inmutabilidad de tags
El framework SHALL comprobar la disponibilidad local y remota del nombre antes de crear o publicar un tag. SHALL impedir sobrescribir, eliminar o desplazar tags existentes y no usar force para tags.

#### Scenario: Colisión local o remota
- **WHEN** el nombre elegido ya existe localmente o en el remoto
- **THEN** se informa del conflicto y no se modifica ninguna etiqueta existente

#### Scenario: Colisión durante el envío
- **WHEN** otro actor crea el tag remoto después de la comprobación
- **THEN** se detiene el envío sin force y se conserva el estado para conciliación

### Requirement: Verificación y conciliación de versiones
El framework SHALL verificar que el tag remoto resuelve al commit esperado, incluida la resolución de tags anotados. SHALL registrar versión, commit, destino y resultado. SHALL detener los reintentos ante una publicación parcial o incierta hasta que la persona concilie los efectos observados.

#### Scenario: Verificación correcta
- **WHEN** el tag remoto resuelve al commit aprobado
- **THEN** se registra la versión como publicada y verificada

#### Scenario: Resultado parcial o incierto
- **WHEN** el código se publica y falla el envío del tag, o no se puede verificar el resultado
- **THEN** se registran los efectos conocidos y se solicita conciliación antes de repetir

### Requirement: Explicación del incremento de versión

El framework SHALL comunicar con palabras sencillas el efecto de la versión estable propuesta y SHALL evaluar el impacto de todos los cambios que entrarán en el tag. Los niveles numéricos SHALL seguir SemVer. Una publicación estable SHALL seguir requiriendo autorización.

#### Scenario: Cambios combinados

- **WHEN** los cambios incluidos desde la última versión publicada tienen distinto impacto
- **THEN** se propone el nivel mayor aplicable y se muestran la versión anterior, la propuesta y su razón

#### Scenario: Actualización de un consumidor

- **WHEN** sync presenta una versión estable posterior
- **THEN** explica qué indica el nivel y presenta las instrucciones de adaptación disponibles antes de pedir autorización
