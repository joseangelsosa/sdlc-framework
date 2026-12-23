# Diseño

QA lee la ficha aprobada, OpenSpec y las pruebas. Devuelve una matriz y hallazgos sin modificar archivos. La sesión responsable conserva la matriz en `.sdlc/changes/ID/qa-coverage.json` y registra su huella en `review.json` después de la revisión.

La matriz contiene escenarios identificados por capacidad, requisito y nombre de escenario, con pares de comprobación e identificador de prueba. Incluye los identificadores de decisiones críticas aplicables a cada escenario. El gate contrasta las referencias con las suites vigentes y la huella de refinamiento. La revisión semántica comprueba que las pruebas afirmen el comportamiento descrito. Además de unittest, los ejecutores pueden entregar informes estructurados mediante una ruta proporcionada por la utilidad. Los comandos genéricos sin resultados por prueba no acreditan escenarios.

Los cambios activos deberán completar la matriz antes de aceptar. Los archivos archivados conservan su formato.
