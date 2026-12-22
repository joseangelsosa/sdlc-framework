# Design

## Context

La utilidad registra actualmente el código de salida y la huella de la candidata. El gate consume ese registro sin conocer el resultado de las pruebas. La configuración actual contiene listas `argv` y no declara el tipo de comprobación.

## Goals / Non-Goals

Se requiere evidencia determinista de suites unittest y una extensión posterior a otros ejecutores. Los comandos genéricos mantienen su contrato. No se incorporan otros ejecutores ni dependencias externas.

## Decisions

- Reconocer invocaciones directas de Python con `-m unittest`, incluidas sus opciones de intérprete compatibles. Permitir declarar el tipo explícitamente para casos configurables y rechazar tipos sin adaptador. No inferir suites a partir del nombre de la comprobación. Los comandos genéricos existentes siguen funcionando.
- Usar un adaptador de la biblioteca estándar unittest que ejecute la suite con un resultado instrumentado y emita un informe estructurado separado de la salida de las pruebas. Mantener argumentos, descubrimiento y código de salida de unittest. La capa común consume informes de adaptadores y aplica la política.
- Registrar identidades y estados observados junto con cantidades coherentes. Distinguir omisiones y pruebas sin resultado; tratar errores de carga, interrupciones, resultados incoherentes y casos que no puedan atribuirse con seguridad como evidencia insuficiente. Los fallos y errores bloquean. Los resultados esperados como fallo y los éxitos inesperados no cuentan como pruebas superadas y se bloquean por defecto.
- Configurar excepciones por identificador exacto de prueba y justificación no vacía. Aplicar la política a omisiones y pruebas identificadas sin ejecución. Exigir al menos una prueba superada efectiva. La política forma parte de la configuración incluida en la huella.
- Registrar versión del formato, tipo, resultados y política aplicada junto con comando y huellas anterior y posterior. El gate vuelve a comprobar suficiencia, coherencia, política y vigencia. Registros antiguos sin evidencia de suite se regeneran. Los registros genéricos históricos conservan su validez si cumplen los controles existentes.
- Actualizar las skills de implementación y revisión y la documentación de configuración. Si el adaptador se aloja en un archivo separado, incorporarlo al manifiesto de distribución y comprobar su instalación mediante las pruebas de sync.

## Risks / Trade-offs

- Los fixtures de clase o módulo pueden omitir casos sin llamar a cada método de prueba. Registrar identidades cuando sean verificables y bloquear cuando no se pueda acreditar la cobertura del inventario.
- Los formatos de texto de unittest varían y las pruebas pueden imprimir mensajes. Separar el informe estructurado evita interpretar texto arbitrario como éxito.
- Los comandos indirectos no se identifican inequívocamente. Documentar la declaración explícita para suites y conservar el comportamiento genérico de comandos sin identificar.

## Migration Plan

La configuración existente de unittest se reconoce automáticamente. Repetir las comprobaciones de suites anteriores para obtener evidencia válida. Distribuir los componentes mediante el manifiesto habitual. Una reversión recupera el comportamiento anterior y exige revisar las evidencias antes de aceptar candidatas.
