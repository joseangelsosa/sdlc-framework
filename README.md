# Framework SDLC Agéntico

Framework local para dirigir cambios de software desde Codex y OpenSpec. El MVP se orienta a generar código y pruebas desde especificaciones, con revisión y aceptación humana.

## Estructura

- .agents/skills contiene la entrada SDLC y las cinco fases.
- .codex/agents contiene perfiles opcionales de revisión técnica y QA.
- tools/sdlc contiene la utilidad de comprobación y sus pruebas.
- openspec contiene la configuración de trabajo del propio framework.
- examples/greeting contiene una demo sintética independiente.
- docs recoge la procedencia y el estado inicial.

## Uso

Se requieren Git, Python 3 y la CLI de OpenSpec disponibles en el entorno. Revisa las instrucciones y la configuración antes de incorporar las skills y la utilidad a otro proyecto. Conserva las instrucciones y skills existentes de ese proyecto.

Para comprobar la utilidad desde la raíz ejecuta:

    python3 -B -m unittest discover -s tools/sdlc/tests -v

En un proyecto de destino, configura .sdlc/project.json con los comandos reales de comprobación y sus plazos. Desde Codex, usa $sdlc junto con la petición. El modo predeterminado asigna todas las responsabilidades a una persona.

Los hooks permanecen desactivados. La utilidad registra comprobaciones y huellas de candidata. Las decisiones de alcance y aceptación se conservan en el resumen del cambio y se verifican durante el procedimiento.
