# Tasks

## 1. Clasificación y contrato

- [x] 1.1 Definir y validar la clasificación de comprobaciones y la política de excepciones por identificador y justificación. Verificar configuraciones existentes, invocaciones directas, comandos genéricos y políticas inválidas. Cubre Clasificación de comprobaciones y Política de omisiones.
- [x] 1.2 Definir el informe versionado y la evaluación común de resultados, con invariantes de cantidades e identidades. Probar resultados vacíos, incompletos, incoherentes y omisiones justificadas. Cubre Resultados efectivos y Política de omisiones.

## 2. Ejecución unittest

- [x] 2.1 Implementar el adaptador de unittest y su informe separado de la salida de pruebas. Probar descubrimiento, éxito, fallo, error, omisión, fixtures y ejecución interrumpida. Cubre Resultados efectivos.
- [x] 2.2 Integrar la ejecución y el registro en la utilidad SDLC con huellas anterior y posterior. Probar la reproducción de una suite omitida, suite vacía, excepción opcional y comprobación genérica. Cubre Clasificación de comprobaciones, Resultados efectivos y Política de omisiones.

## 3. Gate y distribución

- [x] 3.1 Exigir evidencia suficiente de suites en el gate y verificar candidata, comando y política actuales. Probar registros antiguos, alterados, de otra candidata y con omisiones obligatorias, junto con compatibilidad de comprobaciones genéricas. Cubre Evidencia efectiva de suites.
- [x] 3.2 Actualizar las skills de implementación y revisión y documentar configuración, omisiones y regeneración de evidencia. Incluir cualquier archivo distribuible nuevo en el manifiesto y verificar instalación y sincronización con pruebas locales. Cubre Evidencia efectiva de suites y compatibilidad de distribución.

## 4. Validación de candidata

- [x] 4.1 Ejecutar OpenSpec estricto y las comprobaciones del proyecto mediante SDLC, revisar los escenarios y registrar resultados vinculados a la candidata. Verificar que la suite del framework aporta resultados efectivos.

## Workflow follow-up

- Presentar candidata y escenarios para aceptación humana antes de archivar.
- Si corresponde a una corrección compatible, preparar v1.1.1. La publicación requiere autorización específica mediante sdlc-publicar.
- Validar después la distribución real con sync desde Video Studio mediante autorización del flujo correspondiente.
