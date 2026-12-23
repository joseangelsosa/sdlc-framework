# Protección de adaptaciones locales

## Alcance e hito
La petición solicita añadir una instrucción al framework para que los proyectos sincronizados mantengan las adaptaciones fuera de sus componentes gestionados. Hito de actualización de las skills distribuibles, documentación y comprobación aislada de sincronización.

## Decisión
El usuario solicita explícitamente incorporar la regla. No hay dudas funcionales pendientes. Las mejoras comunes se mantienen en origen y las adaptaciones particulares en archivos propios.

## Ciclos
Cero ciclos consumidos.

## Revisión funcional previa
OpenSpec estricto válido. Revisión sin dudas registrada en functional-review.json.

## Candidata y comprobaciones
OpenSpec estricto válido. La prueba de sincronización verificó la actualización de las tres skills distribuibles y la conservación de AGENTS.md y una skill propia, en un proyecto temporal. La suite configurada superó 92 pruebas. Registro `checks/38ab5f09-ecf7-4e41-9f9d-5aca34249754.json`. Candidata `40434afaa27a900f9a1582404bfb3bbcdb46ad1ec7218964bd331838a621a23f`. Revisión técnica y QA sin hallazgos bloqueantes, registradas en review.json y qa-coverage.json. Pendiente de aceptación humana antes de archivar.

## Ajuste solicitado
La persona aclara que el caso concreto era contexto para comprender la importancia de la regla. Se retira de las skills, documentación y datos sintéticos de la prueba. Se mantiene la instrucción general. Primer ciclo de corrección registrado.

## Nueva candidata
OpenSpec estricto válido. Suite de 92 pruebas superada. Registro `checks/ec42c769-fe8d-4a41-9be5-de8ab7c0eb87.json`, candidata `f1acc17cffcfc1287f1e6c287bc25932f46a82b700fb62194e3a77bf40471109`. Pendiente de aceptación humana.

## Aceptación y cierre
La persona indicó «vale, guarda el cambio commit y push y nueva versión para tenerlo listo.» Se registró su aceptación de la candidata f1acc17cffcfc1287f1e6c287bc25932f46a82b700fb62194e3a77bf40471109 y se verificó la puerta de cierre. OpenSpec archivó el cambio en openspec/changes/archive/2026-12-23-proteger-adaptaciones-locales/ y actualizó framework-sync. Se solicita explícitamente commit, push y versión estable.
