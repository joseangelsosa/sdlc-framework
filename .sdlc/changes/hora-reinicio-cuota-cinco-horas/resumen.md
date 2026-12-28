# Reinicio de cuota de 5 h

## Alcance e hito

La persona solicita mostrar cuándo se reinicia la cuota de 5 h en el mismo aviso inicial. La cuota semanal mantiene su formato. Nivel minor por añadir información compatible. Sin publicación ni despliegue.

## Decisiones

Codex proporciona resetsAt en segundos para la ventana de 300 minutos. La skill convierte la marca futura válida a la zona local identificada y añade la fecha si cambia el día. Si falta la marca o la zona, se omite la hora. Si falta el porcentaje, se muestra su ausencia y se conserva el reinicio válido. No se guardan datos de cuenta.

## Revisión y ciclos

Se precisaron las excepciones y la zona visible tras la revisión funcional. Se consumió un ciclo para reforzar las aserciones de unidades y datos inválidos. La primera suite quedó asociada a una candidata anterior. Se repitió sobre la candidata estable.

Las pruebas verifican las instrucciones de la skill. La conversión y presentación durante una apertura real dependen de Codex y se revisaron mediante lectura.

## Candidata para aceptación

Candidata `0afe7890e3911ec34e27a746365cf259df427e97973a52e814687c7faa93156a`. OpenSpec estricto válido y puerta SDLC lista. La comprobación `checks/62c22578-1d7c-4ad8-9864-439a1e1fee69.json` acredita 116 pruebas superadas sin omisiones.

Escenarios para aceptación

- El aviso inicial incluye el reinicio local de 5 h cuando está disponible, con fecha si cambia el día.
- El aviso semanal mantiene su formato.
- Las marcas inválidas o la zona desconocida omiten la hora.
- El reinicio válido se muestra aunque falte el porcentaje.
- Al reanudar no se repite el aviso de apertura.

Queda pendiente la aceptación humana antes de archivar. No se realizó commit, publicación ni despliegue.

## Cierre aceptado

La persona aceptó la candidata conjunta y solicitó guardar, hacer commit, push y publicar una nueva subversión.

Archivo OpenSpec: `openspec/changes/archive/2026-12-28-hora-reinicio-cuota-cinco-horas`.
