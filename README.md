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

## Refinamiento funcional

La skill de definición analiza objetivos, actores, reglas, datos y excepciones pertinentes. Consulta primero las fuentes del proyecto. Para las decisiones de producto pendientes propone opciones con una recomendación justificada cuando hay fundamento. Cada pregunta admite texto libre. La opción recomendada aparece primero y termina en ` (recomendado)` tanto en el selector como en la conversación. Las respuestas actualizan la ficha y pueden abrir otra ronda. La persona responsable valida la ficha y los requisitos antes de implementar.

El registro vive en `.sdlc/changes/ID/refinement.json`. El formato 3 exige presentar la ficha y registrar su validación. Este ejemplo muestra una pregunta de negocio pendiente.

```json
{
  "version": 3,
  "ficha": {
    "objetivo": "Permitir consultar pedidos propios",
    "alcance": "Consulta de pedidos existentes",
    "actores": "Cliente autenticado",
    "reglas": "Solo se muestran pedidos del cliente",
    "datos": "Identificador, fecha y estado",
    "excepciones": "Sin pedidos se muestra una lista vacía",
    "escenarios": "Un cliente consulta sus pedidos y no ve los ajenos",
    "fuentes": "Requisitos del cambio y conversación con la persona responsable"
  },
  "preguntas": [{
    "id": "orden",
    "ronda": 1,
    "pregunta": "¿Qué orden se usa?",
    "motivo": "Determina qué pedidos aparecen primero",
    "critica": true,
    "opciones": ["Más recientes primero (recomendado)", "Más antiguos primero"],
    "recomendacion": "Más recientes primero (recomendado)",
    "justificacion": "Facilita consultar actividad reciente",
    "respuesta": null
  }]
}
```

Para preparar los textos visibles, ejecuta `python3 tools/sdlc/sdlc.py format-options --option "Más antiguos primero" --option "Más recientes primero" --recommended "Más recientes primero"` y usa su lista `opciones` en el selector. Omite `--recommended` si falta fundamento. Los registros de formato 2 siguen siendo legibles; actualízalos al formato 3 antes de registrar una nueva aprobación.

Usa `null` para una respuesta pendiente o una recomendación sin fundamento. En este último caso explica qué información falta en `justificacion`. Una respuesta libre se guarda como texto. Si no hay dudas de negocio, sigue siendo obligatoria la pregunta de validación de la ficha.

Tras incorporar las respuestas, ejecuta `python3 tools/sdlc/sdlc.py refinement --change ID`. La salida incluye `presentation_fingerprint` y los motivos de bloqueo. Presenta la ficha y los requisitos a la persona responsable con opciones para aprobar o corregir y respuesta libre. Registra una pregunta con `tipo` igual a `validacion`, opciones, recomendación y justificación. Guarda en `presentacion` la referencia al mensaje mostrado, en `contenido` la huella `presentation_fingerprint`, en `respuesta` la expresión humana y en `estado` el resultado `aprobada` o `corregida`. Si hay correcciones, incorpora los cambios y presenta otra validación.

Con la última validación aprobada, consulta de nuevo `fingerprint` y registra la misma expresión con `python3 tools/sdlc/sdlc.py refinement --change ID --approve "DECISIÓN" --fingerprint HUELLA --owner RESPONSABLE`. En modo compartido debe aprobar el responsable de `scope`.

Si cambia la ficha, una respuesta o un requisito OpenSpec, revisa el contenido y registra una nueva aprobación. La comprobación también se ejecuta al cerrar la revisión con `gate`. Los cambios activos anteriores a este formato necesitan completar la ficha antes de implementar o aceptar. La utilidad comprueba la estructura y la vigencia del registro. La revisión de las reglas de negocio corresponde a Codex y a la persona responsable.

## Cobertura funcional de QA

QA consulta la ficha aprobada, las decisiones y los escenarios OpenSpec. Contrasta las aserciones de las pruebas con las reglas, incluidos los casos negativos y las excepciones. La sesión responsable guarda la matriz en `.sdlc/changes/ID/qa-coverage.json` y registra la revisión en `review.json`.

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

La revisión de Codex registra `.sdlc/changes/ID/review.json` con `candidate` y una lista `findings`. Cada hallazgo incluye `description`, `blocking` y `resolved`. La revisión semántica y la decisión humana corresponden a Codex y a la persona responsable.

- `python3 tools/sdlc/sdlc.py gate --change ID` comprueba tareas, resultados y hallazgos de la candidata actual.
- Tras la aceptación expresa, `gate --change ID --accept "continúa" --candidate HUELLA` registra la decisión usando la misma utilidad.
- `gate --change ID --require-accepted` comprueba la aceptación antes de archivar con OpenSpec.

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

## Publicación Git opcional

Después del cierre, invoca `$sdlc-publicar` mediante una petición explícita. Consulta [configuración y procedimiento](docs/publicacion-git.md). El cierre nunca ejecuta publicaciones automáticamente.

## Distribución y sincronización

Consulta [incorporación, adopción y uso de sync](docs/sync.md). La skill solicita autorización antes de aplicar cambios y mantiene un registro del origen instalado.
