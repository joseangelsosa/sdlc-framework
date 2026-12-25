## Motivo

Quien dirige un cambio desde Codex móvil necesita ver cómo progresa la interfaz sin tener que abrir la aplicación en el equipo de desarrollo. El framework actual puede retomar el trabajo desde distintos clientes, pero carece de una señal fiable del dispositivo desde el que se envía cada mensaje.

## Cambio propuesto

- Permitir activar y desactivar el modo móvil con una indicación en el hilo de Codex. Sin una indicación, las capturas quedan desactivadas.
- En modo móvil, mostrar en el hilo capturas de la interfaz en ejecución con cada entrega parcial visible del hito y dejar constancia en el resumen.
- En escritorio, presentar la ruta o los pasos para que la persona compruebe la interfaz directamente.

## Alcance e impacto

El hito actualiza la guía de implementación y la documentación del framework. La herramienta de captura se elige entre las disponibles en el proyecto o en Codex. Los hooks permanecen desactivados.

SemVer propuesto: minor. Se añade una modalidad de revisión compatible con los proyectos y flujos existentes.
