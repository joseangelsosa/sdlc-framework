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

Todas las pruebas son obligatorias por defecto. Para permitir una omisión concreta, añade a la comprobación una propiedad `optional_tests` con identificadores completos de unittest y justificaciones, por ejemplo `{"paquete.test_mod.Caso.test_servicio": "Servicio externo opcional"}`. La política queda registrada con el resultado y cualquier cambio invalida la evidencia anterior. Se puede declarar `"type": "unittest"` para una invocación directa reconocida o `"type": "generic"` para un comando genérico. Otros tipos requieren un adaptador disponible. Los comandos genéricos conservan la evaluación por código de salida. Los lanzadores indirectos requieren una invocación directa para usar el adaptador actual.

## Recuperación y hooks opcionales

`python3 tools/sdlc/sdlc.py resume --change ID` recupera el resumen, las referencias a comprobaciones, los ciclos y las ejecuciones pendientes. Devuelve código 1 si hay efectos por conciliar. Una comprobación interrumpida o con plazo agotado conserva su marcador en `.sdlc/changes/ID/pending/`.

Inspecciona los efectos y registra la decisión humana con `python3 tools/sdlc/sdlc.py reconcile --change ID --run UUID --note "DECISIÓN"`. La conciliación conserva el registro en `reconciled/` y permite decidir el siguiente paso. No repite la ejecución.

La plantilla `templates/codex/hooks.json` permanece inactiva. Sus manejadores locales ofrecen contexto en SessionStart y un aviso de ejecuciones pendientes en Stop, con un máximo de una continuación. Para habilitarla en un proyecto se requiere revisar los comandos, ubicar la configuración en la raíz correspondiente y autorizar la confianza en Codex. Las pruebas sintéticas no acreditan activación ni cobertura en cada cliente. No se habilitan hooks automáticamente.

En modo `shared`, configura `responsibilities` en `.sdlc/project.json` con las claves `scope`, `milestone` y `acceptance`. Cada valor identifica a la persona responsable. Una persona puede asumir varias decisiones y el proyecto admite hasta tres responsables.

## Publicación Git opcional

Después del cierre, invoca `$sdlc-publicar` mediante una petición explícita. Consulta [configuración y procedimiento](docs/publicacion-git.md). El cierre nunca ejecuta publicaciones automáticamente.

## Distribución y sincronización

Consulta [incorporación, adopción y uso de sync](docs/sync.md). La skill solicita autorización antes de aplicar cambios y mantiene un registro del origen instalado.
