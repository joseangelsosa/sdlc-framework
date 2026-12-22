# FW-02 — Control de ejecución efectiva de pruebas

## Alcance e hito

Corregir la evaluación de suites mediante evidencia efectiva, con soporte inicial para unittest, omisiones justificadas y comprobaciones genéricas compatibles. Video Studio queda sin modificaciones. El hito propuesto abarca las tareas 1.1–4.1 de `openspec/changes/fw-02/`.

## Decisiones

El responsable del proyecto indicó «sí, continúa» tras la presentación del alcance y diseño. Autorizó preparar y validar el plan con sdlc-planificar.

El responsable indicó «sí» tras la presentación del plan validado. Autoriza implementar las tareas 1.1–4.1 mediante sdlc-implementar.

## Ciclos

Dos ciclos consumidos. `corrections/01.json` registra el ajuste de la prueba de suite vacía para admitir el código 5 de Python. `corrections/02.json` registra la clasificación de procesos sin informe como evidencia insuficiente, con una prueba de interrupción. Presupuesto agotado.

## Candidata y comprobaciones

Candidata `dd2cbfeda95267bffcff52039c421fd3f3b1a82cca0e7c3a8a50c8e6dbb1ec2a`. `openspec validate fw-02 --strict` válido. La comprobación SDLC `checks/346c9a83-b2f4-43dc-af13-8b9666349684.json` registró 62 descubiertas, 62 ejecutadas y superadas, cero fallidas, omitidas y no ejecutadas. Las huellas anterior y posterior coinciden.

## Revisión

Se revisaron clasificación, informe, política, gate, skills y manifiesto. Las pruebas cubren suites vacías y omitidas, fallos y subpruebas, omisiones justificadas, interrupciones, evidencia antigua y comandos genéricos. La prueba de sync verifica la incorporación del adaptador desde un origen Git local simulado. No se modificó Video Studio ni se realizó una sincronización real. Las omisiones de fixtures sin atribución verificable bloquean por evidencia insuficiente. La revisión de la candidata consta en `review.json`.

## Próximo hito

El responsable indicó «sí» para aceptar la candidata indicada. `gate --accept` y `gate --require-accepted` confirmaron su vigencia. OpenSpec archivó el cambio en `openspec/changes/archive/2026-12-22-fw-02/` y actualizó las especificaciones `test-execution` y `review-and-close`.

La corrección conserva la configuración existente para invocaciones directas de unittest y comandos genéricos. Se propone v1.1.1 como corrección compatible. La publicación exige autorización específica mediante sdlc-publicar. La distribución real se validará después con sync desde Video Studio.
