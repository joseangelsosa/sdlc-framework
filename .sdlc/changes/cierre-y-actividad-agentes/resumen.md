# Cierre y actividad de agentes

## Alcance e hito
Ejecutar comprobaciones pendientes antes de cerrar y registrar actividad y modelos por invocación. Hito en `openspec/changes/cierre-y-actividad-agentes/tasks.md`.

## Decisiones
La persona pidió ejecutar pruebas automáticamente y mostrar cuándo actúan los agentes y qué modelo utilizan. Los perfiles actuales no fijan modelos. El registro distingue la solicitud del modelo efectivo acreditado por el entorno.

## Continuidad
Ciclos de corrección: 0.

## Revisión y candidata
Candidata 2ed39a92f31c9df10ea3e7f9d565e7763ab018c6f0305aaad1c78b73b6e77ae2. Suite unit con 89 pruebas superadas. Evidencia en checks/ec996162-fe30-4763-9363-748dfe8d7aa6.json. OpenSpec estricto válido. Matriz y revisión en qa-coverage.json y review.json.
La auditoría de perfiles no encontró modelos explícitos. El registro de la sesión principal conserva el modelo efectivo sin verificar. No se invocaron subagentes durante esta comprobación. Pendiente de aceptación humana.

## Prueba posterior de invocación
La persona solicitó invocaciones reales con datos sintéticos. Se iniciaron QA y revisión con modelos solicitados distintos y ambos devolvieron resultados correctos. Los identificadores y resultados constan en agent-invocation-synthetic.json. Los eventos se añadieron después de recibir las respuestas, por lo que sus fechas no acreditan el instante de inicio. La herramienta no comunicó el modelo efectivo ni acreditó la carga de perfiles TOML del proyecto.

## Prueba nativa comunicada por la persona
La salida compartida muestra dos hilos hijos con roles sdlc-qa y sdlc-revisor. Sus contextos posteriores registran gpt-6.2-sol y gpt-6.3-astra respectivamente, coincidentes con los perfiles de la demo. Ambos responden correctamente. Los contextos iniciales comparten el turno del hilo principal con gpt-6-luna. La evidencia resumida consta en native-codex-model-context-user.json. No hay un identificador de modelo servido por el proveedor en la salida compartida, por lo que la ejecución efectiva del modelo permanece sin verificar.

## Cierre aceptado

Decisión humana: «sí acepto, haz además commit y push y subida de versión para actualizar en mi proyecto».

Candidata aceptada: `d6d40002b89ec92d090afbbfb2231f129124ef5b21fdee9205f837b39f2b4eb9`.

Archivo OpenSpec: `openspec/changes/archive/2026-12-23-cierre-y-actividad-agentes`.
