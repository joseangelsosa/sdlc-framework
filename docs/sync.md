# Sincronización del framework

## Actualización automática al iniciar SDLC

La primera skill SDLC de cada tarea ejecuta `python3 -B tools/sdlc/sync.py ensure` desde la raíz. Consulta la versión estable del origen registrado y aplica las actualizaciones sin conflictos ni decisiones pendientes. Al instalar, crea o actualiza `.sdlc/framework.lock.json` con la versión, el commit y las huellas verificadas.

Si hay modificaciones locales en conflicto o faltan decisiones de configuración, la actualización se detiene y la skill `$sync` guía su resolución. Una instalación anterior sin origen verificable requiere adopción. Si el origen no está disponible y existe un registro válido, se informa y se puede continuar con la versión instalada. El repositorio de desarrollo del framework se identifica mediante `framework_development` en su configuración y conserva su árbol de trabajo.

La skill `$sync` consulta los tags estables del repositorio Git de origen. El registro `.sdlc/framework.lock.json` conserva el origen, el tag, el commit y las huellas de los archivos gestionados. El manifiesto distribuido delimita los destinos permitidos.

## Uso

Pregunta en Codex desde la carpeta del proyecto «¿Está instalado el Framework SDLC? Comprueba la versión sin modificar nada». La skill de sincronización debería seleccionarse a partir de la pregunta. Para actualizar, pide a Codex que sincronice el framework. La skill comprueba la versión y revisa la configuración aunque la instalación esté al día. Pregunta por las decisiones pendientes y muestra las asignaciones de modelos y el plazo para revisar la política. Puedes solicitar un cambio de valor en esa misma sincronización.

El plan muestra novedades, operaciones, configuración y conflictos. Las escrituras requieren autorizar la huella del plan completo. Los conflictos requieren resolución manual y un plan nuevo. Si la versión y la configuración están al día, sync termina sin escrituras.

## Incorporación inicial

Sigue los dos primeros pasos del [README](../README.md#instalar-en-un-proyecto-nuevo) para preparar el repositorio del proyecto y generar el plan inicial con una copia temporal del instalador. El plan solo consulta el origen y el estado del proyecto. La aplicación del plan instala los archivos del manifiesto en la raíz indicada con `--root`, guarda las decisiones en `.sdlc/project.json` y registra el origen verificado en `.sdlc/framework.lock.json`. Git sigue usando el historial y los remotos del proyecto. OpenSpec y `AGENTS.md` pertenecen al proyecto y se preparan por separado.

En Codex, responde a las preguntas del plan mediante el selector y autoriza el plan concreto cuando esté completo. Abre un hilo nuevo desde la raíz para que Codex cargue las skills y la configuración instaladas.

### Instalar desde terminal

Usa la misma terminal del plan inicial. Crea `respuestas.json` dentro de la carpeta temporal que muestra `printf '%s\n' "$SDLC_BOOTSTRAP_DIR"`. Guarda las respuestas con las claves de `configuration.questions` y vuelve a planificar si aparecen preguntas condicionales. Este ejemplo corresponde a un proyecto Python nuevo con pruebas `unittest` en `tests/`. Adapta el comando a las pruebas reales de tu proyecto y comprueba los modelos admitidos en el plan.

```json
{
  "design_patterns": false,
  "max_correction_cycles": 2,
  "responsibility_mode": "single",
  "checks": [
    {
      "id": "unit",
      "argv": ["python3", "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
      "timeout_seconds": 120
    }
  ],
  "publication": null,
  "models.principal": "gpt-6-luna",
  "models.sdlc-analista-funcional": "gpt-6.2-sol",
  "models.sdlc-qa": "gpt-6.2-sol",
  "models.sdlc-revisor": "gpt-6.1-terra"
}
```

Desde la raíz del proyecto, vuelve a generar el plan con tus respuestas.

```sh
python3 -B "$SDLC_BOOTSTRAP_DIR/framework/tools/sdlc/sync.py" --root "$PWD" \
  --answers "$SDLC_BOOTSTRAP_DIR/respuestas.json" plan
```

Revisa `version`, `commit` y `operations`. Cuando `configuration.questions` y `conflicts` estén vacíos, copia el valor de `approval` y sustituye `HUELLA` en el siguiente comando. Si cambia el plan antes de aplicar, vuelve a generarlo y revísalo de nuevo.

```sh
python3 -B "$SDLC_BOOTSTRAP_DIR/framework/tools/sdlc/sync.py" --root "$PWD" \
  --answers "$SDLC_BOOTSTRAP_DIR/respuestas.json" apply --approve HUELLA
```

### Instalar desde Windows PowerShell

Si usas PowerShell, conserva la ventana en la que ejecutaste el paso 2 del README. Las variables `$SDLC_BOOTSTRAP_DIR` y `$installer` contienen las rutas de la copia temporal. Desde la carpeta de tu proyecto abre el archivo de respuestas con Bloc de notas.

```powershell
$respuestas = Join-Path $SDLC_BOOTSTRAP_DIR "respuestas.json"
notepad $respuestas
```

Copia el ejemplo JSON anterior y adapta las respuestas a tu proyecto. Si usas Python para las pruebas, cambia el primer elemento de `argv` por dos elementos, `"py", "-3"`. Guarda el archivo con el nombre `respuestas.json` y cierra Bloc de notas. Vuelve a planificar.

```powershell
py -3 -B $installer --root "$PWD" --answers $respuestas plan
```

Revisa el plan como se explica arriba. Solo cuando no haya preguntas ni conflictos y hayas autorizado el plan, sustituye `HUELLA` por el valor de `approval` y ejecuta

```powershell
py -3 -B $installer --root "$PWD" --answers $respuestas apply --approve HUELLA
```

Continúa con la comprobación de la instalación en el [paso 3 del README](../README.md#3-revisa-e-instala-en-codex) y prueba tu primera petición en el [paso 4](../README.md#4-prueba-tu-primera-petición).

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

La skill de entrada distribuida exige usar OpenSpec y las fases SDLC para todos los cambios. Si el proyecto propone omitir el flujo para un cambio concreto, necesita autorización expresa de la persona y debe registrar la decisión en `.sdlc/` antes de la omisión. El tamaño del cambio no concede permiso.

Al incorporar el framework, incluye esta regla en el `AGENTS.md` del proyecto para que se aplique desde la recepción de cualquier petición. Conserva las instrucciones propias del proyecto y presenta el ajuste a la persona para su autorización.

En un proyecto consumidor, mantén las adaptaciones particulares fuera de los componentes gestionados por sync, incluidas las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y `.sdlc/framework.lock.json` para identificar las rutas gestionadas. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización.

Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben incorporarse al repositorio de origen para distribuirse en futuras versiones.

## Recuperación

La aplicación prepara copias temporales de los archivos afectados. Si falla la restauración, la utilidad informa de la ubicación de las copias y conserva un `journal.json` con las rutas originales. Revisa el contenido y concilia los archivos antes de repetir la operación. Las copias pueden contener modificaciones locales y deben custodiarse y eliminarse cuando termine la recuperación.
