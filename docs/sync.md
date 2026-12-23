# Sincronización del framework

La skill `$sync` consulta los tags estables del repositorio Git de origen. El registro `.sdlc/framework.lock.json` conserva el origen, el tag, el commit y las huellas de los archivos gestionados. El manifiesto distribuido delimita los destinos permitidos.

## Uso

Invoca `$sync` desde la raíz del proyecto. Si ya está actualizado, la consulta termina sin escrituras. Si existe una actualización, revisa las novedades y los conflictos antes de autorizar el plan. La skill vuelve a comprobar el estado antes de aplicarlo.

Para inspeccionar manualmente se puede ejecutar `python3 -B tools/sdlc/sync.py plan`. La aplicación requiere la huella del plan aprobado mediante `apply --approve HUELLA`. Los conflictos requieren resolución manual y un plan nuevo. Las modificaciones locales que no interfieren con cambios de origen se conservan.

## Incorporación inicial

Codex necesita tener acceso a la skill para reconocer `$sync`. Para un proyecto sin ella, obtén una copia temporal de una versión estable que incluya sync y ejecuta su utilidad indicando la raíz del proyecto. Sustituye TAG_ESTABLE y RUTA_PROYECTO por valores reales.

```sh
git clone --branch TAG_ESTABLE --depth 1 https://github.com/joseangelsosa/sdlc-framework.git /tmp/sdlc-bootstrap
python3 -B /tmp/sdlc-bootstrap/tools/sdlc/sync.py --root RUTA_PROYECTO plan
python3 -B /tmp/sdlc-bootstrap/tools/sdlc/sync.py --root RUTA_PROYECTO apply --approve HUELLA
```

Ejecuta la última orden solo después de autorizar el plan concreto. La incorporación instala la skill en el proyecto. Elimina la copia temporal cuando ya no la necesites. La versión v1.0.0 carece del manifiesto de sincronización. La incorporación mediante este procedimiento estará disponible cuando se publique una versión que lo incluya.

## Adopción

Si ya existen componentes sin registro, identifica el SHA completo del framework del que proceden. Ejecuta `python3 -B tools/sdlc/sync.py --adopt SHA_COMPLETO plan` desde una copia disponible de la utilidad. Revisa las diferencias y autoriza el mismo plan con `--adopt SHA_COMPLETO apply --approve HUELLA`. La adopción registra los archivos comprobados y deja la versión sin tag cuando se adopta un commit histórico. Después consulta y autoriza por separado la actualización.

Cuando la utilidad todavía no existe en el proyecto, ejecútala desde la copia temporal descrita antes con `--root RUTA_PROYECTO`. Los archivos antiguos deben coincidir con el commit indicado. Conserva y resuelve las modificaciones locales antes de completar la adopción.

## Límites

Solo se gestionan rutas del manifiesto permitidas por la utilidad. El código de aplicación, AGENTS.md, las configuraciones propias, OpenSpec y los registros históricos quedan fuera de la sincronización. Las plantillas de hooks permanecen inactivas. No se instalan dependencias ni se crean commits, tags o publicaciones.

En un proyecto consumidor, mantén las adaptaciones particulares fuera de los componentes gestionados por sync, incluidas las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y `.sdlc/framework.lock.json` para identificar las rutas gestionadas. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización.

Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben incorporarse al repositorio de origen para distribuirse en futuras versiones.

## Recuperación

La aplicación prepara copias temporales de los archivos afectados. Si falla la restauración, la utilidad informa de la ubicación de las copias y conserva un `journal.json` con las rutas originales. Revisa el contenido y concilia los archivos antes de repetir la operación. Las copias pueden contener modificaciones locales y deben custodiarse y eliminarse cuando termine la recuperación.
