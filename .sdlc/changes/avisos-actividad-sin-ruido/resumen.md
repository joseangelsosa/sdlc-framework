# Avisos de actividad sin ruido

## Alcance e hito

La persona autorizó retirar el aviso habitual sobre el modelo sin verificar. La candidata conserva los datos técnicos y comunica diferencias acreditadas. Sin commit, publicación ni despliegue.

## Decisiones

Mostrar solo la fase para la sesión principal, por ejemplo «Planificación en curso». Mantener el anuncio de las delegaciones y el estado técnico de verificación. Comparar el modelo efectivo con el configurado y solicitado cuando consten, o con la política si ambos faltan.

## Revisión y ciclos

La revisión funcional y técnica identificó ajustes de compatibilidad y referencia de modelos. Se consumieron dos ciclos de corrección. La primera suite pasó sus pruebas pero cambió la candidata durante la ejecución. Se repitió sobre la candidata estable. Los anuncios conversacionales se revisaron mediante lectura de la skill y carecen de prueba automática con un proveedor real.

## Candidata para aceptación

Candidata `0c78b5c5592fe4dc61859dcd9271d040db75fac1d803f6dec3ad20c9bc733320`. OpenSpec estricto válido, revisión funcional vigente y puerta SDLC lista. La comprobación `checks/2f32c6f3-4147-4dc6-8dda-763f7c94c488.json` acredita 114 pruebas superadas sin omisiones.

Escenarios para aceptación

- La fase principal muestra «Planificación en curso» y conserva los datos técnicos.
- Las delegaciones mantienen su anuncio y registro.
- Una diferencia acreditada queda registrada como discrepancia y la skill indica comunicarla.
- La falta de evidencia queda registrada sin aviso habitual.
- El fin conserva el vínculo con el inicio.

La comunicación conversacional se revisó en las instrucciones. No se verificó con un proveedor externo real. Queda pendiente la aceptación humana antes de archivar. No se realizó commit, publicación ni despliegue.

## Candidata conjunta actualizada

El cambio posterior de cuota modificó la misma skill. Se contrastó que mantiene las instrucciones de actividad y se repitió la suite para la candidata conjunta `0afe7890e3911ec34e27a746365cf259df427e97973a52e814687c7faa93156a`. La puerta vuelve a estar lista para aceptación. La candidata anterior queda sustituida.

## Cierre aceptado

La persona aceptó la candidata conjunta y solicitó guardar, hacer commit, push y publicar una nueva subversión.

Archivo OpenSpec: `openspec/changes/archive/2026-12-28-avisos-actividad-sin-ruido`.
