# Sincronización del framework

La skill `$sync` consulta los tags estables del repositorio Git de origen. El registro `.sdlc/framework.lock.json` conserva el origen, el tag, el commit y las huellas de los archivos gestionados. El manifiesto distribuido delimita los destinos permitidos.

## Uso

Invoca `$sync` desde la raíz del proyecto. La skill comprueba la versión y revisa la configuración aunque la instalación esté al día. Pregunta por las decisiones pendientes y muestra las asignaciones de modelos y el plazo para revisar la política. Puedes solicitar un cambio de valor en esa misma sincronización.

El plan muestra novedades, operaciones, configuración y conflictos. Las escrituras requieren autorizar la huella del plan completo. Los conflictos requieren resolución manual y un plan nuevo. Si la versión y la configuración están al día, sync termina sin escrituras.

## Incorporación inicial

Para un proyecto sin la skill, obtén una copia temporal de una versión estable que incluya sync y usa su utilidad indicando la raíz del proyecto. Sustituye `TAG_ESTABLE` y `RUTA_PROYECTO` por valores reales.

```sh
git clone --branch TAG_ESTABLE --depth 1 https://github.com/joseangelsosa/sdlc-framework.git /tmp/sdlc-bootstrap
python3 -B /tmp/sdlc-bootstrap/tools/sdlc/sync.py --root RUTA_PROYECTO plan
```

En Codex, responde a las preguntas del plan mediante el selector. Desde terminal, guarda las respuestas en un JSON con las claves que aparecen en `configuration.questions`. Usa un archivo temporal y añade las respuestas conforme aparezcan decisiones condicionales. Por ejemplo, estas respuestas parciales solo serían aplicables si se presentan esas tres claves.

```json
{
  "design_patterns": true,
  "max_correction_cycles": 2,
  "models.principal": "gpt-6.2-sol"
}
```

Vuelve a planificar con el archivo y aplica la huella del plan concreto después de autorizarlo.

```sh
python3 -B /tmp/sdlc-bootstrap/tools/sdlc/sync.py --root RUTA_PROYECTO --answers RESPUESTAS_JSON plan
python3 -B /tmp/sdlc-bootstrap/tools/sdlc/sync.py --root RUTA_PROYECTO --answers RESPUESTAS_JSON apply --approve HUELLA
```

En un consumidor que ya tiene la utilidad, usa `python3 -B tools/sdlc/sync.py` desde su raíz con las mismas opciones. Elimina las copias temporales cuando hayas concluido. Si la actualización se aplicó con una utilidad anterior a la configuración asistida, repite sync con la utilidad nueva para completar las decisiones.

## Decisiones de configuración

- **Patrones de diseño.** Con `design_patterns` activado, el diseño OpenSpec documenta los patrones aplicables al cambio y cómo verificar la separación de responsabilidades. Con la opción desactivada, SDLC trabaja con las convenciones del proyecto y sus requisitos vigentes.
- **Correcciones y responsables.** Dos ciclos compartidos son la recomendación inicial. El modo compartido solicita responsables para alcance, hito y aceptación.
- **Comprobaciones.** Cada comando requiere un identificador, una lista de argumentos y un plazo en segundos. La selección puede incluir tipo de informe y excepciones justificadas.
- **Publicación opcional.** Usa `null` en la respuesta `publication` para dejarla sin configurar o `{}` para indicar que quieres configurar los datos de publicación. La integración usa un repositorio privado de GitHub. Publicar requiere autorización específica.
- **Modelos.** Las recomendaciones provienen de la política de la versión objetivo. Las asignaciones aplicadas quedan en `.sdlc/project.json` y en los perfiles TOML gestionados. El registro conserva las huellas verificadas y, cuando se personaliza un perfil, la huella de su plantilla de origen. Codex puede necesitar un hilo nuevo para cargar el modelo principal actualizado.

## Adopción

Si ya existen componentes sin registro, identifica el SHA completo del framework del que proceden. Ejecuta `python3 -B tools/sdlc/sync.py --adopt SHA_COMPLETO plan` desde una copia disponible de la utilidad. Revisa las diferencias y autoriza el mismo plan con `--adopt SHA_COMPLETO apply --approve HUELLA`. La adopción registra los archivos comprobados y deja la versión sin tag cuando se adopta un commit histórico. Después consulta y autoriza por separado la actualización.

Cuando la utilidad todavía no existe en el proyecto, ejecútala desde la copia temporal descrita antes con `--root RUTA_PROYECTO`. Los archivos antiguos deben coincidir con el commit indicado. Conserva y resuelve las modificaciones locales antes de completar la adopción.

## Límites

Solo se gestionan rutas del manifiesto permitidas por la utilidad. El código de aplicación, AGENTS.md, OpenSpec y los registros históricos quedan fuera de la sincronización. En el archivo de preferencias SDLC se conservan las claves ajenas a las decisiones confirmadas. Las plantillas de hooks permanecen inactivas. No se instalan dependencias ni se crean commits, tags o publicaciones.

En un proyecto consumidor, mantén las adaptaciones particulares fuera de los componentes gestionados por sync, incluidas las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y `.sdlc/framework.lock.json` para identificar las rutas gestionadas. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización.

Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben incorporarse al repositorio de origen para distribuirse en futuras versiones.

## Recuperación

La aplicación prepara copias temporales de los archivos afectados. Si falla la restauración, la utilidad informa de la ubicación de las copias y conserva un `journal.json` con las rutas originales. Revisa el contenido y concilia los archivos antes de repetir la operación. Las copias pueden contener modificaciones locales y deben custodiarse y eliminarse cuando termine la recuperación.
