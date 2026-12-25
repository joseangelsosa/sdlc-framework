# Framework SDLC Agéntico

Framework local para dirigir cambios de software desde Codex y OpenSpec. El MVP se orienta a generar código y pruebas desde especificaciones, con revisión y aceptación humana.

## Estructura

- .agents/skills contiene la entrada SDLC y las cinco fases.
- .codex/agents contiene perfiles opcionales de revisión técnica y QA.
- tools/sdlc contiene la utilidad de comprobación y sus pruebas.
- openspec contiene la configuración de trabajo del propio framework.
- examples/greeting contiene una demo sintética independiente.
- docs recoge la procedencia y el estado inicial.

## Uso

Se requieren Git, Python 3 y la CLI de OpenSpec disponibles en el entorno. Revisa las instrucciones y la configuración antes de incorporar las skills y la utilidad a otro proyecto. Conserva las instrucciones y skills existentes de ese proyecto.

Para comprobar la utilidad desde la raíz ejecuta:

    python3 -B -m unittest discover -s tools/sdlc/tests -v

En un proyecto de destino, configura .sdlc/project.json con los comandos reales de comprobación y sus plazos. Desde Codex, usa $sdlc junto con la petición. El modo predeterminado asigna todas las responsabilidades a una persona.

Los hooks permanecen desactivados. La utilidad registra comprobaciones y huellas de candidata. Las decisiones de alcance y aceptación se conservan en el resumen del cambio y se verifican durante el procedimiento.

## Refinamiento y revisión funcional

La definición consulta la petición, el código y OpenSpec para identificar reglas y dudas. Pregunta por las decisiones funcionales que las fuentes no resuelven. Agrupa las preguntas, ofrece recomendaciones fundamentadas cuando proceda y admite respuestas libres.

En Codex, las skills usan la herramienta de entrada interactiva disponible para mostrar opciones seleccionables. La recomendación aparece primero con ` (recomendado)` y su motivo. La persona puede escribir una respuesta personalizada desde el selector. Si Codex no ofrece la herramienta, el flujo informa del bloqueo y espera a disponer de ella para resolver la decisión pendiente.

La planificación genera proposal, design, specs y tasks. Después realiza una segunda lectura de esos artefactos frente a la petición y la ficha: alcance, reglas, escenarios, excepciones y coherencia. Si encuentra dudas, pregunta antes de construir, incorpora las respuestas y repite la revisión. Si no quedan dudas, continúa sin pedir aprobación de la ficha o del plan.

Guarda la ficha y las preguntas en `.sdlc/changes/ID/refinement.json` con `version: 4`. La ficha contiene textos para `objetivo`, `alcance`, `actores`, `reglas`, `datos`, `excepciones`, `escenarios` y `fuentes`. Cada pregunta conserva `id`, `ronda`, `pregunta`, `motivo`, `critica`, `opciones`, `recomendacion`, `justificacion` y `respuesta`. Usa null si falta la respuesta o no hay recomendación. La opción recomendada aparece primero y termina en ` (recomendado)`. Si hace falta texto libre, las opciones pueden quedar vacías.

Ejecuta `python3 tools/sdlc/sdlc.py refinement --change ID --require-review`. La salida incluye `review_fingerprint` aun cuando falte la revisión. Guarda `.sdlc/changes/ID/functional-review.json` con `huella` igual a esa huella, `revisor` identificando la sesión responsable, `resultado` igual a `sin_dudas` o `con_dudas`, `dudas` con los identificadores pendientes y `evidencias` con textos que describan la revisión de `alcance`, `reglas`, `escenarios`, `excepciones` y `coherencia`.

La comprobación bloquea si faltan evidencias, quedan respuestas pendientes o cambia el contenido revisado. Marcar tareas terminadas conserva la huella; cambiar su texto requiere revisar de nuevo. La utilidad comprueba la consistencia del registro; la lectura semántica corresponde a la sesión. Los formatos anteriores siguen disponibles para consultar registros históricos; antes de construir, migra al formato 4 y realiza la revisión.

## Revisar interfaces desde el móvil

Escribe «estoy desde el móvil» en el hilo de Codex para activar las capturas durante la implementación. Cada vez que una vista o un estado con cambios visibles esté listo para probar, Codex muestra en el hilo una captura real de la interfaz en ejecución y registra su referencia en el resumen del cambio. Si la herramienta de captura o la presentación de la imagen no están disponibles, Codex indica el motivo y facilita los pasos de revisión disponibles.

Cuando vuelvas a Codex Desktop, escribe «estoy desde escritorio» en el mismo hilo. Las capturas quedan desactivadas y Codex te indica cómo abrir y probar la vista. Los hilos nuevos comienzan con las capturas desactivadas. Las comprobaciones del proyecto y la aceptación humana se mantienen en ambos casos.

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

Al iniciar una especificación nueva, el mensaje de apertura indica la cuota restante de Codex en la ventana de 5 horas y la semanal. Si la sesión no puede consultar alguna ventana, la indica como no disponible y sigue con la definición.

Ejecuta `python3 -B tools/sdlc/sdlc.py agents --change ID --check-policy` para contrastar las asignaciones del proyecto con los perfiles Codex. El registro comprueba que las solicitudes de modelo correspondan a la asignación del agente. Codex puede aplicar ajustes externos al proyecto. Estas utilidades requieren Python 3.11 o posterior.

## Actividad de agentes en Codex

`python3 -B tools/sdlc/sdlc.py phase-identity --phase definición` muestra agente, fase y modelo configurado antes de que exista un cambio OpenSpec. La sesión principal anuncia cada fase y los agentes delegados. Registra el inicio con `worklog --change ID --event start --agent NOMBRE --phase FASE` y añade `--runtime-id` y `--requested-model` cuando estén disponibles. Usa el identificador `run` devuelto para registrar el fin con `worklog --change ID --event end --run RUN --status completed` o con el estado `failed` o `cancelled`. Consulta el historial con `worklog --change ID`.

El registro identifica el modelo efectivo cuando el entorno aporta evidencia mediante `--effective-model`, `--runtime-id` y `--evidence`. Si los metadatos son insuficientes, la interfaz indica que el modelo efectivo está sin verificar.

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
