# Capturas de interfaz en modo móvil

## Alcance e hito

La persona quiere seguir el progreso de las interfaces desde Codex móvil y probarlas directamente desde escritorio. El hito añade a la guía de implementación y a la documentación capturas reales en el hilo en cada entrega parcial con una vista o estado modificado y listo para probar.

El framework carece de una señal documentada y verificada del dispositivo que origina el mensaje. La propuesta activa el modo mediante una indicación explícita en el hilo, admite el cambio a escritorio y deja las capturas desactivadas por defecto.

SemVer propuesto: minor, por añadir un flujo optativo compatible.

## Estado

La persona autorizó el hito con «Revisado. Adelante con el cambio». Cero ciclos de corrección consumidos.

## Implementación y ensayo visual

El modo se aplica desde la guía de implementación distribuida por sync. El README documenta la activación, la vuelta a escritorio y el comportamiento en un hilo nuevo.

En un ensayo con una vista local de seguimiento de pedidos, Chrome generó dos capturas: «En preparación» en la primera entrega y «Enviado» en la segunda. Se inspeccionaron los PNG y se enlazaron durante el trabajo. En una tercera entrega se simuló la vuelta a escritorio: se indicaron los pasos para comprobar «Entregado» y se omitió la captura.

- Entrega 1: `capturas-movil-entrega-1.png` en los artefactos de la sesión.
- Entrega 2: `capturas-movil-entrega-2.png` en los artefactos de la sesión.
- Captura no disponible: se comprobó la instrucción de comunicar la limitación, registrarla y facilitar los pasos disponibles. El primer intento de Chrome bajo el sandbox terminó sin imagen y se recuperó con una ejecución local autorizada.

La generación de imágenes y el flujo de revisión se ensayaron aquí. Queda por verificar la visualización desde la app móvil real.

## Candidata y comprobaciones

Candidata `5e292fb7e9d437f00fe7462b3528fef83909a07ab94075520284392ebb892b9c`. OpenSpec estricto validó el cambio y las ocho especificaciones vigentes. La suite configurada superó 107 de 107 pruebas, sin omisiones, incluidas las seis comprobaciones de las instrucciones del flujo. Evidencia en `checks/9f6e1d79-5577-49cf-958a-1387f8922b96.json`, `qa-coverage.json` y `review.json`. La revisión funcional previa sigue vigente.

La clasificación se mantiene en minor por añadir un flujo optativo compatible.

## Cierre

La persona aceptó la candidata indicada y autorizó su publicación con «Apruebo. Guarda commit y push para sync». La decisión queda vinculada a la huella en `acceptances/`. OpenSpec incorporó los requisitos a `code-generation` y archivó el cambio en `openspec/changes/archive/2026-12-25-capturas-en-modo-movil`. Las ocho especificaciones vigentes pasaron la validación estricta tras el archivo. OpenSpec emitió un aviso no bloqueante por los nombres en español de las secciones de la propuesta archivada.
