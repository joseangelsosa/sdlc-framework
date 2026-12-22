# Publicación Git opcional

## Why

El cierre SDLC deja una candidata aceptada en local. Hace falta un procedimiento reproducible y autorizado para publicar proyectos en un repositorio remoto, como en Video Studio.

## What Changes

- Sugerir la publicación al cerrar y conservar el repositorio local sin confirmación.
- Guiar la autenticación y la conexión de GitHub con Codex cuando sea necesaria.
- Añadir la skill opcional `sdlc-publicar` después del cierre, invocada explícitamente.
- Configurar proveedor, nombre, prefijo, visibilidad, remoto y rama en el proyecto.
- Ofrecer inspección y un plan revisable antes de cualquier efecto Git o GitHub.
- Permitir commit, creación privada, configuración del remoto, push y verificación con autorización específica.
- Ofrecer versionado estable opcional mediante tags Git vMAJOR.MINOR.PATCH, con propuesta semántica y autorización vinculada al commit.
- Incorporar integración GitHub mediante `gh`, pruebas simuladas, documentación y ejemplos.

## Capabilities

### New Capabilities
- `git-publication`: planificación y publicación Git opcional con proveedores intercambiables.

### Modified Capabilities

Ninguna.

## Impact

Nueva skill, utilidad y adaptador GitHub, configuración del proyecto y plantilla de destino, pruebas y documentación. El versionado sirve a cualquier proyecto, incluido el framework. FW-01 y la skill sync quedan fuera del cambio. La publicación del propio framework requiere otra instrucción específica.

## Criterios de aceptación de la ampliación

- La última versión estable procede de tags remotos válidos y se compara numéricamente.
- El responsable puede aceptar o cambiar la propuesta MAJOR, MINOR o PATCH.
- La publicación ordinaria no crea tags. La estable requiere autorización vinculada a versión, destino y commit.
- El tag elegido está libre y su resolución remota coincide con el commit aprobado.
- Ningún tag existente se modifica o elimina. Los conflictos detienen la operación.
- El diario identifica versión, commit y resultado. Los efectos parciales o inciertos requieren conciliación antes de repetir.
- El comportamiento funciona para cualquier proyecto SDLC. FW-01, sync y GitHub Releases quedan fuera de alcance.
