# Framework SDLC Agéntico

Describe en Codex qué quieres cambiar en tu proyecto. El framework te ayuda a definir el cambio, implementarlo y probarlo. Tú revisas el resultado antes de aceptarlo.

[Instalar el framework](#instalar-en-un-proyecto-nuevo) · [Escribir tu primera petición](#4-prueba-tu-primera-petición) · [Referencia técnica](#referencia-técnica)

La [guía del visor de pruebas](docs/visor-skill.md) explica cómo habilitar su skill opcional.

## Instalar en un proyecto nuevo

El framework se instala dentro de la carpeta de tu proyecto. Tu proyecto conserva su propio historial de Git y, si ya está en GitHub, su conexión con ese repositorio.

```mermaid
flowchart TD
    prep["1 · Prepara la carpeta"] --> download["2 · Descarga el instalador"]
    download --> install["3 · Revisa e instala en Codex"]
    install --> start["4 · Escribe tu primera petición"]
```

### Antes de empezar

Necesitas Git, Python 3.11 o posterior y OpenSpec. Si ya tienes las herramientas, comprueba sus versiones en la tabla. Si necesitas instalarlas o nunca has abierto una terminal, abre la sección opcional de abajo.

| Herramienta | Para qué sirve | Comprobación |
| --- | --- | --- |
| Git | Descarga el framework y guarda el historial del proyecto. | `git --version` |
| Python | Ejecuta el instalador. | `python3 --version` en macOS/Linux o `py -3 --version` en Windows |
| OpenSpec | Guarda lo que debe hacer cada cambio y cómo comprobarlo. | `openspec --version` o `openspec.cmd --version` en PowerShell |
| Codex | Te guía en la instalación y en tu primera petición. | Abre la aplicación. |

<details>
<summary>Instalar Git, Python y OpenSpec desde cero · Windows, macOS y Linux</summary>

Esta guía empieza desde cero. Elige tu sistema y sigue sus pasos. Necesitas conexión a Internet. Si ya tienes una herramienta, comprueba su versión y continúa con la siguiente.

#### Abrir la terminal

La terminal es una ventana donde escribes instrucciones al ordenador.

- **Windows** — Pulsa Inicio, escribe **PowerShell** y abre **Windows PowerShell**. No elijas «Ejecutar como administrador». También puedes abrir Terminal desde Inicio y seleccionar PowerShell.
- **macOS** — Pulsa **⌘ + espacio**, escribe **Terminal** y pulsa Intro.
- **Linux** — Busca **Terminal** en el menú de aplicaciones. En muchas distribuciones también funciona **Ctrl + Alt + T**.

Copia solo el contenido de cada bloque de comandos. Pégalo en la terminal con **Ctrl + V** en Windows, **⌘ + V** en macOS o **Ctrl + Mayús + V** en muchas terminales Linux. Pulsa **Intro** para ejecutar. No copies el nombre del ordenador ni los símbolos que aparecen antes de escribir. Cuando una comprobación funciona, verás un número de versión, por ejemplo «git version 2…» o «Python 3.13…». Si aparece un error, revisa el apartado final antes de continuar.

#### Windows

1. Comprueba si tienes Git y Python con `git --version` y `py -3 --version`. Si falta alguno, instala el que necesites con los comandos siguientes, uno por uno.

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.13 -e
```

2. Si Windows pide permiso para instalar, revisa el nombre del programa antes de aceptar. Si `winget` no existe, instala **App Installer** desde Microsoft Store o usa los instaladores oficiales de [Git](https://git-scm.com/download/win) y [Python](https://www.python.org/downloads/windows/). En el instalador tradicional de Python, marca **Add Python to PATH** si aparece.
3. Para instalar OpenSpec necesitas Node.js y npm. Comprueba `node --version`. Si falta o es anterior a 22.20.0, instala la versión LTS.

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

4. Cierra PowerShell y ábrelo de nuevo. Comprueba primero `openspec.cmd --version`. Si muestra 1.14.1, pasa al paso 5. Si muestra otra versión, consulta con el responsable del proyecto antes de cambiarla. Si el comando no existe, instala OpenSpec con npm.

```powershell
npm.cmd install -g @fission-ai/openspec@1.14.1
```

5. Comprueba las herramientas.

```powershell
git --version
py -3 --version
node --version
openspec.cmd --version
```

Python debe mostrar 3.11 o posterior y OpenSpec debe mostrar 1.14.1. En Windows, usa `py -3` cuando una instrucción diga `python3`. En PowerShell puedes usar `openspec.cmd` si `openspec` da un error de política de ejecución.

#### macOS

1. Comprueba Git con `git --version`. Si aparece una ventana para instalar las herramientas de línea de comandos de Apple, acepta la instalación y espera. También puedes abrirla con

```sh
xcode-select --install
```

2. Comprueba Python con `python3 --version`. Si falta o es anterior a 3.11, abre [Python para macOS](https://www.python.org/downloads/macos/), descarga un instalador estable de Python 3.13 y ábrelo. Sigue las instrucciones del instalador. Cierra y vuelve a abrir Terminal.
3. Para OpenSpec, continúa en **Node.js y OpenSpec en macOS y Linux**.

#### Linux

Estos comandos sirven para Ubuntu 24.04 o posterior y Debian 12 o posterior. En Fedora usa el bloque indicado. Si utilizas otra distribución, consulta su gestor de paquetes.

Ubuntu o Debian

```sh
sudo apt update
sudo apt install git python3 curl
```

Fedora

```sh
sudo dnf install git python3 curl
```

`sudo` puede pedir la contraseña de tu cuenta. Al escribirla no se muestran caracteres. Pulsa Intro al terminar. Comprueba `python3 --version`. Se necesita Python 3.11 o posterior. Si tu distribución ofrece una versión anterior, consulta sus instrucciones para instalar una versión más reciente sin sustituir el Python del sistema.

Continúa en **Node.js y OpenSpec en macOS y Linux**.

#### Node.js y OpenSpec en macOS y Linux

Comprueba `node --version` y `npm --version`. Para esta ruta necesitas Node.js 22.20.0 o posterior. Si ya los tienes, pasa al último bloque. La guía recomienda esa línea compatible y mantenida. OpenSpec 1.14.1 declara un mínimo de Node 20.19.0, pero Node 20 ya terminó su soporte.

Si faltan o Node es anterior a 22.20.0, puedes instalar Node con nvm. El instalador oficial de nvm descarga scripts y puede añadir una línea a la configuración de tu terminal. Consulta [las instrucciones de nvm](https://github.com/nvm-sh/nvm#installing-and-updating) antes de ejecutarlo.

```sh
curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.42.0/install.sh | bash
```

Cierra y abre la terminal. Si `nvm` no se reconoce, en la instalación predeterminada puedes cargarlo con `. "$HOME/.nvm/nvm.sh"`. Después instala Node 22 y comprueba su versión.

```sh
nvm install 22
node --version
npm --version
```

Comprueba primero `openspec --version`. Si muestra 1.14.1, ya puedes continuar. Si muestra otra versión, consulta con el responsable del proyecto antes de cambiarla. Si el comando no existe, instala OpenSpec y comprueba su versión.

```sh
npm install -g @fission-ai/openspec@1.14.1
openspec --version
```

#### Comprobar y resolver problemas

- Si un comando no se reconoce, cierra la terminal, vuelve a abrirla y repite la comprobación. Reinicia también Codex si ya estaba abierto al instalar las herramientas.
- Si Python muestra una versión anterior a 3.11, instala una versión compatible siguiendo la sección de tu sistema.
- Si npm muestra un error de permisos en macOS o Linux, evita usar `sudo npm`. Revisa la instalación de nvm y ejecuta `nvm use 22` antes de repetir la instalación.
- Si sigues viendo un error, copia el mensaje y pregunta a Codex qué significa. Evita compartir contraseñas o tokens.

La guía fija OpenSpec 1.14.1 porque es la versión comprobada en el proyecto. Si ya tienes otra versión, consulta con el responsable del proyecto antes de cambiarla. Fuentes oficiales de [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/), [OpenSpec](https://openspec.dev/docs/installation) y [Node.js](https://nodejs.org/en/download).

Cuando termines, continúa en el paso 1 del README.

</details>

### 1. Prepara la carpeta

Elige la opción que corresponda a tu proyecto.

<details>
<summary>Voy a crear un proyecto en mi equipo</summary>

En la terminal, sitúate en la carpeta donde quieres guardar el proyecto. Puedes cambiar `mi-proyecto` por el nombre que prefieras.

```sh
mkdir mi-proyecto
cd mi-proyecto
git init -b main
```

Si la carpeta ya existe, ábrela y ejecuta `git init -b main` solo si todavía no usa Git.

</details>

<details>
<summary>Mi proyecto ya está en GitHub</summary>

Abre el repositorio **de tu proyecto** en GitHub y pulsa **Code → HTTPS**. Copia la dirección y úsala en lugar de `URL_DEL_PROYECTO` en el primer comando. El segundo abre la carpeta que acaba de crearse. Si ya tienes el proyecto en tu equipo, abre su carpeta directamente.

```sh
git clone URL_DEL_PROYECTO mi-proyecto
cd mi-proyecto
```

</details>

Desde la carpeta del proyecto, ejecuta este comando si aún no existe `openspec/config.yaml`. En PowerShell puedes usar `openspec.cmd` en lugar de `openspec`.

```sh
openspec init . --tools none
```

**Al terminar** verás la carpeta `openspec/` dentro de tu proyecto.

### 2. Descarga el instalador

Copia y pega el bloque completo en la misma terminal. El instalador prepara una propuesta con la versión estable disponible y los archivos que incorporará a tu proyecto.

```sh
SDLC_BOOTSTRAP_DIR=$(mktemp -d) &&
git clone --branch v1.9.0 --depth 1 \
  https://github.com/joseangelsosa/sdlc-framework.git "$SDLC_BOOTSTRAP_DIR/framework" &&
python3 -B "$SDLC_BOOTSTRAP_DIR/framework/tools/sdlc/sync.py" --root "$PWD" plan &&
printf '\nRuta del instalador: %s\n' "$SDLC_BOOTSTRAP_DIR/framework/tools/sdlc/sync.py"
```

Si usas **Windows PowerShell**, copia este bloque en su lugar.

```powershell
$SDLC_BOOTSTRAP_DIR = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $SDLC_BOOTSTRAP_DIR | Out-Null
git clone --branch v1.9.0 --depth 1 https://github.com/joseangelsosa/sdlc-framework.git (Join-Path $SDLC_BOOTSTRAP_DIR "framework")
if ($LASTEXITCODE -eq 0) {
    $installer = Join-Path $SDLC_BOOTSTRAP_DIR "framework/tools/sdlc/sync.py"
    py -3 -B $installer --root "$PWD" plan
    if ($LASTEXITCODE -eq 0) { Write-Output "Ruta del instalador: $installer" }
}
```

**Al terminar** copia la dirección que aparece junto a **Ruta del instalador** en la última línea.

### 3. Revisa e instala en Codex

1. Abre en Codex **la carpeta de tu proyecto**.
2. Copia el mensaje de abajo en un chat y cambia `RUTA_DEL_INSTALADOR` por la dirección del paso anterior.
3. Responde las preguntas de Codex. Para una prueba en tu equipo, puedes dejar la publicación sin configurar.
4. Revisa la versión y los archivos que Codex te muestra. Cuando estés conforme, autoriza la instalación en el chat.

> Ayúdame a instalar el Framework SDLC en este proyecto. Usa `python3 -B "RUTA_DEL_INSTALADOR" --root "$PWD" plan` desde la carpeta del proyecto. En Windows usa `py -3` en lugar de `python3`. Pregúntame por la configuración y ayúdame a elegir cómo comprobar los cambios. Guarda mis respuestas en un JSON temporal y vuelve a generar el plan con `--answers` antes de `plan`. Enséñame la versión, el commit y los archivos afectados. Aplica el plan con `apply --approve`, su huella y el mismo archivo de respuestas cuando te dé mi autorización.

> [!IMPORTANT]
> Si Codex señala un conflicto con un archivo que ya existe, pídele que te muestre el archivo afectado. Resuelve el conflicto y revisa el nuevo plan antes de autorizarlo.

**Al terminar** Codex debe confirmar la instalación. En tu proyecto aparecerá el archivo `.sdlc/framework.lock.json` con la versión y la procedencia del framework.

<details>
<summary>Comprobar la instalación desde la terminal</summary>

Ejecuta estos comandos desde la carpeta de tu proyecto.

```sh
git rev-parse --show-toplevel
git remote -v
python3 -m json.tool .sdlc/framework.lock.json
python3 -B tools/sdlc/sdlc.py phase-identity --phase definición
```

En Windows PowerShell, usa este bloque en lugar del anterior.

```powershell
git rev-parse --show-toplevel
git remote -v
py -3 -m json.tool .sdlc/framework.lock.json
py -3 -B tools/sdlc/sdlc.py phase-identity --phase definición
```

La primera línea muestra la carpeta principal de tu proyecto. Si lo clonaste de GitHub, `origin` debe mostrar la dirección de **tu proyecto**. Si lo creaste en tu equipo con `git init`, el segundo comando no mostrará nada hasta que configures una conexión a GitHub. El registro del framework muestra su dirección de origen (`source`), versión (`version`) y revisión exacta (`commit`).

</details>

### 4. Prueba tu primera petición

Abre un chat nuevo de Codex en la misma carpeta de tu proyecto. Escribe una pregunta normal, por ejemplo

> ¿Está instalado el Framework SDLC en este proyecto? Comprueba qué versión tengo sin modificar nada.

Codex debería seleccionar la skill de sincronización, revisar el registro disponible e informar del estado. Si falta la instalación o no puede verificarla, te explicará cómo continuar. Una consulta informativa no autoriza instalar ni actualizar.

Para pedir un cambio, describe lo que necesitas con tus propias palabras. Por ejemplo

> Añade un saludo que acepte un nombre. Si escribo «Ana», el resultado debe ser «Hola, Ana». Compruébalo con una prueba.

Codex debería seleccionar el flujo SDLC, ayudarte a concretar la petición y mostrarte cómo comprobar el resultado antes de aceptarlo. Si no reconoce la skill, pídele que revise las skills disponibles en la carpeta del proyecto. [Guía de sincronización](docs/sync.md).

## Revisar interfaces desde el móvil

Escribe «estoy desde el móvil» en el hilo de Codex para activar las capturas durante la implementación. Cada vez que una vista o un estado con cambios visibles esté listo para probar, Codex muestra en el hilo una captura real de la interfaz en ejecución y registra su referencia en el resumen del cambio. Si la herramienta de captura o la presentación de la imagen no están disponibles, Codex indica el motivo y facilita los pasos de revisión disponibles.

Cuando vuelvas a Codex Desktop, escribe «estoy desde escritorio» en el mismo hilo. Las capturas quedan desactivadas y Codex te indica cómo abrir y probar la vista. Los hilos nuevos comienzan con las capturas desactivadas. Las comprobaciones del proyecto y la aceptación humana se mantienen en ambos casos.

### Compartir una prueba web en directo

La skill `ver-prueba-en-directo` permite pedir a Codex que ejecute una prueba web y te entregue un enlace privado para verla desde el móvil. Por ejemplo

> Reproduce la prueba del carrito y déjame verla en directo.

Sync instala la skill por defecto y permite excluirla mediante un plan autorizado. Para usarla, instala la CLI `visor-pruebas` y configura Tailscale Serve privado en el Mac que ejecuta la prueba. Sigue la [guía del visor](docs/visor-skill.md#preparar-cada-mac).

El visor muestra una pestaña web dedicada. No comparte una ventana nativa, la terminal ni una pantalla existente. El enlace de invitación es privado y de un solo uso. El directo caduca a los 15 minutos. Cerrar el vídeo no acredita que la prueba haya superado sus comprobaciones.

## Referencia técnica

<details>
<summary>Ver configuración, pruebas y flujo completo de trabajo</summary>

Para instalar el framework sin Codex, consulta la [instalación manual avanzada](docs/sync.md#instalar-desde-terminal).

## Estructura

- .agents/skills contiene la entrada SDLC y las cinco fases.
- .codex/agents contiene perfiles opcionales de revisión técnica y QA.
- tools/sdlc contiene la utilidad de comprobación y sus pruebas.
- openspec contiene la configuración de trabajo del propio framework.
- examples/greeting contiene una demo sintética independiente.
- docs recoge la procedencia y el estado inicial.

## Uso

Para comprobar la utilidad en el repositorio del framework, ejecuta desde su raíz:

    python3 -B -m unittest discover -s tools/sdlc/tests -v

En un proyecto de destino, configura .sdlc/project.json con los comandos reales de comprobación y sus plazos. Desde Codex, describe tu necesidad en lenguaje natural para que seleccione la skill SDLC. El modo predeterminado asigna todas las responsabilidades a una persona.

Todo cambio sigue OpenSpec y las fases SDLC, incluidos ajustes pequeños de código, documentación o configuración. Para omitir el flujo en un cambio concreto se requiere autorización expresa de la persona y registrar la decisión en `.sdlc/`. El tamaño o la importancia aparente no autorizan excepciones.

### Entornos locales de prueba

Levantar, detener o reiniciar un entorno local con comandos existentes, o ejecutar pruebas existentes, no requiere OpenSpec si la operación no modifica archivos del proyecto. Los temporales aislados pueden guardarse fuera del proyecto o en ubicaciones locales ignoradas destinadas a esa prueba, sin alterar datos preexistentes.

Si el arranque exige corregir código, scripts, pruebas o configuración del proyecto, aplica SDLC a esa modificación. Implementar o modificar instaladores, infraestructura y flujos de despliegue, así como desplegar a producción, también sigue SDLC. Desplegar a producción requiere autorización específica. Ante efectos inciertos o potencialmente destructivos, aclara el alcance antes de ejecutar.

Los hooks permanecen desactivados. La utilidad registra comprobaciones y huellas de candidata. Las decisiones de alcance y aceptación se conservan en el resumen del cambio y se verifican durante el procedimiento.

## Refinamiento y revisión funcional

La definición consulta la petición, el código y OpenSpec para identificar reglas y dudas. Pregunta por las decisiones funcionales que las fuentes no resuelven. Agrupa las preguntas, ofrece recomendaciones fundamentadas cuando proceda y admite respuestas libres.

En Codex, las skills usan la herramienta de entrada interactiva disponible para mostrar opciones seleccionables. La recomendación aparece primero con ` (recomendado)` y su motivo. La persona puede escribir una respuesta personalizada desde el selector. Si Codex no ofrece la herramienta, el flujo informa del bloqueo y espera a disponer de ella para resolver la decisión pendiente.

La planificación genera proposal, design, specs y tasks. Después realiza una segunda lectura de esos artefactos frente a la petición y la ficha: alcance, reglas, escenarios, excepciones y coherencia. Si encuentra dudas, pregunta antes de construir, incorpora las respuestas y repite la revisión. Si no quedan dudas, continúa sin pedir aprobación de la ficha o del plan.

Guarda la ficha y las preguntas en `.sdlc/changes/ID/refinement.json` con `version: 4`. La ficha contiene textos para `objetivo`, `alcance`, `actores`, `reglas`, `datos`, `excepciones`, `escenarios` y `fuentes`. Cada pregunta conserva `id`, `ronda`, `pregunta`, `motivo`, `critica`, `opciones`, `recomendacion`, `justificacion` y `respuesta`. Usa null si falta la respuesta o no hay recomendación. La opción recomendada aparece primero y termina en ` (recomendado)`. Si hace falta texto libre, las opciones pueden quedar vacías.

Ejecuta `python3 tools/sdlc/sdlc.py refinement --change ID --require-review`. La salida incluye `review_fingerprint` aun cuando falte la revisión. Guarda `.sdlc/changes/ID/functional-review.json` con `huella` igual a esa huella, `revisor` identificando la sesión responsable, `resultado` igual a `sin_dudas` o `con_dudas`, `dudas` con los identificadores pendientes y `evidencias` con textos que describan la revisión de `alcance`, `reglas`, `escenarios`, `excepciones` y `coherencia`.

La comprobación bloquea si faltan evidencias, quedan respuestas pendientes o cambia el contenido revisado. Marcar tareas terminadas conserva la huella; cambiar su texto requiere revisar de nuevo. La utilidad comprueba la consistencia del registro; la lectura semántica corresponde a la sesión. Los formatos anteriores siguen disponibles para consultar registros históricos; antes de construir, migra al formato 4 y realiza la revisión.

## Cobertura funcional de QA

QA consulta la ficha revisada, las decisiones y los escenarios OpenSpec. Contrasta las aserciones de las pruebas con las reglas, incluidos los casos negativos y las excepciones. La sesión responsable guarda la matriz en `.sdlc/changes/ID/qa-coverage.json` y registra la revisión en `review.json`.

La matriz usa la huella de `refinement --change ID` y claves con la capacidad, el requisito y el escenario separados por `::`. Cada referencia identifica la comprobación configurada y el identificador de una prueba superada.

```json
{
  "refinement": "HUELLA_DE_REFINAMIENTO",
  "scenarios": {
    "pedidos::Consulta propia::Pedido ajeno": {
      "decisions": ["acceso"],
      "tests": [{"check": "unit", "id": "test_pedidos.Caso.test_pedido_ajeno"}]
    }
  }
}
```

Incluye todos los escenarios añadidos o modificados y vincula cada decisión crítica con al menos un escenario. Si no hay decisiones críticas, usa una lista vacía. En `review.json` conserva `candidate` y `findings`, añade `qa_coverage` con el SHA-256 de los bytes de la matriz y `qa_notes` con la revisión de la ficha, las excepciones y las aserciones. La huella se obtiene con `python3 -c 'import hashlib, pathlib; print(hashlib.sha256(pathlib.Path(".sdlc/changes/ID/qa-coverage.json").read_bytes()).hexdigest())'` tras sustituir `ID`.

Ejecuta `python3 tools/sdlc/sdlc.py gate --change ID`. El gate bloquea referencias omitidas, inexistentes o desactualizadas. Los comandos genéricos conservan su resultado técnico y no acreditan escenarios sin resultados por prueba. Si cambian la ficha, la matriz o las pruebas, actualiza la revisión y ejecuta las comprobaciones necesarias. La correspondencia entre las aserciones y la regla requiere juicio de QA.

## Correcciones compartidas

Desde la raíz, `python3 tools/sdlc/sdlc.py cycles --change ID` consulta el presupuesto. Antes de corregir un fallo atribuible, reserva un ciclo con `--reason "motivo"`. El comando registra el motivo y la candidata en `.sdlc/changes/ID/corrections/`. Devuelve código 1 si se agotó el presupuesto y código 2 ante un registro inválido. La implementación y la revisión comparten estos registros. La utilidad no modifica el código del proyecto.

## Revisión y aceptación

Antes de presentar o cerrar una candidata, `python3 tools/sdlc/sdlc.py ensure-checks --change ID` ejecuta las comprobaciones configuradas sin evidencia vigente. Reutiliza resultados válidos de la misma candidata. Un fallo o una ejecución sin conciliar bloquea el avance. Las suites se registran en `checks/` y conservan sus resultados por prueba cuando existe un adaptador compatible.

La revisión de Codex registra `.sdlc/changes/ID/review.json` con `candidate` y una lista `findings`. Cada hallazgo incluye `description`, `blocking` y `resolved`. La revisión semántica y la decisión humana corresponden a Codex y a la persona responsable.

- `python3 tools/sdlc/sdlc.py gate --change ID` comprueba tareas, resultados y hallazgos de la candidata actual.
- Tras la aceptación expresa, `gate --change ID --accept "continúa" --candidate HUELLA` registra la decisión usando la misma utilidad.
- `gate --change ID --require-accepted` comprueba la aceptación antes de archivar con OpenSpec.

## Configuración del proyecto

La incorporación y `$sync` revisan las decisiones guardadas en `.sdlc/project.json` y preguntan por los valores pendientes. El plan autorizado guarda las respuestas y aplica los modelos elegidos en la configuración de Codex. Consulta el [procedimiento de instalación y sincronización](docs/sync.md).

`design_patterns` activa o desactiva la exigencia de patrones de diseño para los cambios de la aplicación. Cuando está activo, OpenSpec documenta los patrones aplicables y la revisión comprueba sus responsabilidades. `max_correction_cycles` permite elegir cualquier entero no negativo. La recomendación inicial es dos ciclos compartidos por cambio.

## Política de modelos

La política versionada en `tools/sdlc/model-policy.json` recomienda GPT-6 Luna para coordinar e implementar desde la sesión principal, GPT-6.1 Terra para análisis habitual y revisión técnica, y GPT-6.2 Sol para análisis funcional crítico y QA. Astra queda excluido. Sync conserva las elecciones válidas del proyecto y pide las asignaciones pendientes. Si cambias el modelo principal, abre un hilo nuevo para que Codex pueda cargar la selección.

Al iniciar una especificación nueva, el mensaje de apertura indica la cuota restante de Codex en la ventana de 5 horas y la semanal. Cuando Codex facilita un reinicio válido de 5 h y se conoce la zona local, el aviso incluye la hora en esa zona y la fecha si es otro día. La cuota semanal se muestra sin hora de reinicio. Si la sesión no puede consultar alguna ventana, la indica como no disponible y sigue con la definición.

Ejecuta `python3 -B tools/sdlc/sdlc.py agents --change ID --check-policy` para contrastar las asignaciones del proyecto con los perfiles Codex. El registro comprueba que las solicitudes de modelo correspondan a la asignación del agente. Codex puede aplicar ajustes externos al proyecto. Estas utilidades requieren Python 3.11 o posterior.

## Actividad de agentes en Codex

`python3 -B tools/sdlc/sdlc.py phase-identity --phase definición` devuelve la fase y los datos técnicos del modelo antes de que exista un cambio OpenSpec. El mensaje habitual omite el estado del modelo sin verificar. La sesión principal anuncia cada fase y los agentes delegados. Registra el inicio con `worklog --change ID --event start --agent NOMBRE --phase FASE` y añade `--runtime-id` y `--requested-model` cuando estén disponibles. Usa el identificador `run` devuelto para registrar el fin con `worklog --change ID --event end --run RUN --status completed` o con el estado `failed` o `cancelled`. Consulta el historial con `worklog --change ID`.

El registro identifica el modelo efectivo cuando el entorno aporta evidencia mediante `--effective-model`, `--runtime-id` y `--evidence`. Si los metadatos son insuficientes, el registro técnico conserva el estado sin verificar, que se omite en los avisos habituales. Las discrepancias acreditadas se comunican.

La utilidad devuelve código 1 ante condiciones pendientes y 2 ante registros inválidos. Los registros locales presuponen un entorno de confianza.

## Ejecución efectiva de pruebas

Las invocaciones directas de `python3 -m unittest` se reconocen automáticamente en `checks[].argv`. La utilidad registra resultados por identificador y cantidades de pruebas descubiertas, ejecutadas, superadas, fallidas, omitidas y no ejecutadas. El gate exige al menos una prueba superada y bloquea fallos, omisiones obligatorias y evidencia incompleta. Repite las suites con registros anteriores a FW-02.

Todas las pruebas son obligatorias por defecto. Para permitir una omisión concreta, añade a la comprobación una propiedad `optional_tests` con identificadores y justificaciones, por ejemplo `{"paquete.test_mod.Caso.test_servicio": "Servicio externo opcional"}`. La política queda registrada con el resultado y cualquier cambio invalida la evidencia anterior. Se puede declarar `"type": "unittest"` para una invocación directa reconocida o `"type": "generic"` para un comando genérico. Los comandos genéricos conservan la evaluación por código de salida.

Para otros ejecutores configura `"type": "structured"`. El comando recibe la ruta `SDLC_TEST_REPORT` en su entorno y debe escribir allí un informe JSON con `version` igual a 1, `runner` con el nombre del ejecutor, `complete` booleano, `tests_run` con la cantidad iniciada, `issues` como lista y `tests` con objetos `id`, `started` y `state`. Los estados admitidos son `passed`, `failed`, `skipped`, `not_run`, `expected_failure` y `unexpected_success`. El gate valida el informe y exige pruebas superadas para acreditar escenarios.

## Recuperación y hooks opcionales

`python3 tools/sdlc/sdlc.py resume --change ID` recupera el resumen, las referencias a comprobaciones, los ciclos y las ejecuciones pendientes. Devuelve código 1 si hay efectos por conciliar. Una comprobación interrumpida o con plazo agotado conserva su marcador en `.sdlc/changes/ID/pending/`.

Inspecciona los efectos y registra la decisión humana con `python3 tools/sdlc/sdlc.py reconcile --change ID --run UUID --note "DECISIÓN"`. La conciliación conserva el registro en `reconciled/` y permite decidir el siguiente paso. No repite la ejecución.

La plantilla `templates/codex/hooks.json` permanece inactiva. Sus manejadores locales ofrecen contexto en SessionStart y un aviso de ejecuciones pendientes en Stop, con un máximo de una continuación. Para habilitarla en un proyecto se requiere revisar los comandos, ubicar la configuración en la raíz correspondiente y autorizar la confianza en Codex. Las pruebas sintéticas no acreditan activación ni cobertura en cada cliente. No se habilitan hooks automáticamente.

En modo `shared`, configura `responsibilities` en `.sdlc/project.json` con las claves `scope`, `milestone` y `acceptance`. Cada valor identifica a la persona responsable. Una persona puede asumir varias decisiones y el proyecto admite hasta tres responsables.

## Versionado semántico

El framework y sus proyectos usan tres números en el formato `MAYOR.MENOR.PARCHE`. Una versión **mayor** avisa de algo que requiere adaptación. Una versión **menor** añade una función compatible o avisa de una retirada futura. Un **parche** corrige un problema conservando los usos existentes. Desde `1.4.2`, las tres propuestas serían `2.0.0`, `1.5.0` y `1.4.3`, respectivamente.

El SDLC propone el nivel al definir el cambio, verifica la compatibilidad durante la revisión y explica el efecto antes de publicar o actualizar. [Guía de versionado y publicación](docs/publicacion-git.md#versiones-estables-opcionales), [SemVer 2.0.0](https://semver.org/lang/es/).

## Publicación Git opcional

Después del cierre, invoca `$sdlc-publicar` mediante una petición explícita. Consulta [configuración y procedimiento](docs/publicacion-git.md). El cierre nunca ejecuta publicaciones automáticamente.

## Distribución y sincronización

Consulta [incorporación, adopción y uso de sync](docs/sync.md). La skill solicita autorización antes de aplicar cambios y mantiene un registro del origen instalado.

</details>

## Autor y licencia

Creado por **José Ángel Sosa** · [GitHub](https://github.com/joseangelsosa).

El Framework SDLC Agéntico es un proyecto abierto con licencia [MIT](LICENSE). Puedes usarlo, modificarlo y distribuirlo según sus términos. El contenido importado del visor conserva su procedencia y se rige por los términos de su [repositorio de origen](https://github.com/joseangelsosa/visor-pruebas-directo).
