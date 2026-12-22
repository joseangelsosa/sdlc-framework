# Evaluación final del MVP

Fecha 22 de diciembre de 2026.

## Resultado

La base local está disponible para un piloto supervisado. Los cuatro hitos se aceptaron y archivaron en OpenSpec. La aceptación del último hito corresponde a la candidata `082a0200f0ea0b10a4b8686feb2faccbc486306b439b64a58996ed959face447`, anterior a su archivo.

La validación final de OpenSpec pasó para cuatro especificaciones y las 16 pruebas unitarias pasaron después del archivo. El entorno de confianza local y el juicio semántico de Codex siguen siendo necesarios. La aceptación en todas las interfaces y el uso de hooks en runtime conservan los límites indicados abajo.

## Criterios funcionales

| Criterio | Resultado y evidencia |
| --- | --- |
| 1. Petición, alcance e hito | Flujo preparado en `spec-workflow` y cuatro cambios OpenSpec del propio framework. Las fases y decisiones se registraron en `.sdlc/changes/`. La selección automática por el selector de cada cliente queda sin acreditar. |
| 2. Construcción y revisión | Utilidad y skills implementadas durante `generacion-y-comprobacion` y `revision-y-cierre`. Las pruebas ejercitan comandos y resultados ligados a la candidata. El recorrido con una aplicación independiente sigue pendiente del piloto. |
| 3. Paradas | Pruebas de fallo, plazo, candidata modificada, presupuesto agotado y ejecución pendiente. El alcance y la atribución de fallos requieren revisión de Codex. Los permisos efectivos dependen del entorno. |
| 4. Aceptación | Las pruebas de `gate` cubren hallazgos bloqueantes con pruebas verdes, tareas pendientes, evidencia obsoleta y aceptación de otra candidata. Los cuatro cierres locales registran la decisión sobre la versión presentada. |
| 5. Recuperación | Pruebas en procesos locales recuperan resumen, registros y presupuesto. Una ejecución con plazo agotado queda pendiente de conciliación. La conciliación conserva la decisión registrada. |
| 6. Interfaces | EV-05 documentó continuidad práctica entre CLI, VS Code, Desktop y móvil al Mac. En la evaluación se comprobó recuperación desde sesiones nuevas de Desktop. Los hooks del framework solo se probaron con eventos sintéticos y siguen desactivados. No se repitió la matriz entre clientes. |
| 7. Independencia | El núcleo usa comandos configurables y una demo sintética. Las pruebas cubren responsable único y asignaciones explícitas para hasta tres personas. No se incorporaron dependencias de Video Studio. No se infieren costes ni modelos efectivos sin evidencia. |

## Evidencias y límites

- Especificaciones vigentes en `openspec/specs/` y cambios archivados en `openspec/changes/archive/`.
- Decisiones, comprobaciones y aceptaciones en `.sdlc/changes/`. Las salidas extensas locales pueden no estar versionadas.
- Pruebas en `tools/sdlc/tests/`. Ejecución final mediante `python3 -B -m unittest discover -s tools/sdlc/tests -v`.
- Alcance aprobado en [ALCANCE-FUNCIONAL-MVP.md](ALCANCE-FUNCIONAL-MVP.md). Investigación y reservas originales en [sdlc-framework-evaluation](https://github.com/joseangelsosa/sdlc-framework-evaluation).

## Siguiente paso

Preparar el alcance funcional de Video Studio como proyecto independiente. Usar un primer hito pequeño para observar la generación de código y pruebas desde especificaciones en un proyecto real. Mantener el audio importado inicialmente y las decisiones de tecnologías de la aplicación fuera del núcleo. La activación de hooks y la publicación requieren autorización específica.
