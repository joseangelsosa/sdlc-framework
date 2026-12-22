# Design

## Context

El framework distribuye archivos de proyecto y utiliza Python y Git. La publicación y el versionado ya disponen de lógica SemVer reutilizable. El diseño no depende de ninguna aplicación consumidora.

## Goals / Non-Goals

Garantizar una instalación trazable y una actualización revisable con protección de contenido local. Quedan fuera las dependencias, hooks activos, publicaciones, commits y cambios en aplicaciones.

## Decisions

- Un manifiesto versionado enumerará archivos distribuibles y destinos permitidos. Incluirá las skills, agentes, utilidades necesarias y la plantilla inactiva de hooks. Se excluirán AGENTS.md, configuración de proyecto, pruebas y registros históricos del proyecto de destino. Validar rutas relativas, límites de directorio y enlaces simbólicos antes de escribir.
- La utilidad Python estándar usará Git mediante argumentos separados. Consultará `ls-remote --tags` y reutilizará `publication_semver.latest` y `parse`. Resolverá tags anotados al commit. La igualdad de versión y SHA del registro termina la consulta sin descargar ni recorrer archivos.
- Para un plan distinto se obtendrán los objetos requeridos en un repositorio temporal aislado. No se modificarán remotos ni referencias Git del proyecto. Se leerán el manifiesto y los archivos desde el commit fijado, con validación de sus rutas. Las novedades se resumirán desde el historial Git disponible.
- El registro `.sdlc/framework.lock.json` contendrá versión de esquema, origen, tag o null, SHA y huellas SHA-256 por ruta gestionada. Para adoptar una copia antigua se contrastará con el árbol del commit indicado, usando un inventario explícito de rutas antiguas si ese commit carece de manifiesto. Nunca se inferirá un SHA solo por parecido parcial. Las diferencias quedarán visibles y requerirán resolución antes de una adopción completa.
- La comparación de tres vías usará origen instalado, contenido local y destino. Las modificaciones locales afectadas, eliminaciones locales y rutas nuevas ocupadas se marcarán como conflictos. Los archivos retirados solo podrán eliminarse si estaban gestionados y siguen iguales al origen. Los archivos ajenos se conservarán.
- El plan incluirá origen, destino, operaciones, conflictos y huellas del estado observado. La aplicación exigirá autorización expresa vinculada al plan y revalidará el estado antes de escribir. Ante conflicto pendiente o plan obsoleto se detendrá. Se prepararán copias de recuperación de los archivos afectados y se intentará restaurarlas ante fallo; se informarán efectos residuales si la restauración falla. El registro se escribirá al final tras verificar los archivos.
- La skill guiará inspección, autorización y aplicación. La documentación explicará cómo incorporar inicialmente la skill a Codex en un proyecto nuevo. No se instalará nada globalmente de forma automática.

## Risks / Trade-offs

- Una copia anterior puede contener cambios propios o un origen desconocido. Se requiere evidencia del commit y resolución explícita de diferencias.
- El remoto puede cambiar entre consultas. El plan fija SHA y se comprueba su vigencia antes de aplicar.
- Las escrituras múltiples pueden fallar parcialmente. Las copias temporales y su registro se conservan si la restauración falla. Se evita declarar éxito sin verificar.
- Una instalación antigua puede carecer de manifiesto. La adopción usará un inventario explícito de rutas históricas y evidencia del commit de origen.

## Migration Plan

1. Distribuir la nueva skill junto con el manifiesto en una futura versión autorizada.
2. Inicializar proyectos nuevos o adoptar instalaciones existentes mediante un plan revisado.
3. Verificar los componentes y escribir el registro local. Ante fallo, restaurar los archivos afectados y conservar el estado de recuperación si quedan efectos pendientes.

La candidata v1.1.0 se validará localmente. Las pruebas de actualización usarán repositorios Git temporales con tags controlados. La publicación real corresponde a sdlc-publicar con autorización específica.
