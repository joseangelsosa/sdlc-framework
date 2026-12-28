# Guía de incorporación en proyectos nuevos

## Alcance e hito

La petición solicita documentar en GitHub cómo instalar el framework en proyectos nuevos con un repositorio propio, siguiendo el modelo de Video Studio. La candidata explica en `README.md` la preparación del repositorio, la instalación guiada con Codex y la primera petición con `$sdlc`. `docs/sync.md` desarrolla la alternativa por terminal. El procedimiento usa el instalador vigente del contrato `framework-sync`.

## Decisiones

- Usar `v1.9.0` como versión de arranque y dejar que sync resuelva el tag estable de destino.
- Preparar OpenSpec con `--tools none` para que las skills de Codex procedan de la instalación del framework.
- Documentar tanto la creación con `git init` como el caso de un proyecto clonado. El remoto del proyecto y el origen del framework tienen funciones independientes.
- Para el ejemplo de terminal, utilizar un proyecto Python con `unittest` y publicación sin configurar.

## Candidata y comprobaciones

SHA-256 del diff inicial de `README.md` y `docs/sync.md`: `c035f70b8a368712ca80843f9625153fb721e417ed5f77c2fcc2c3647a5f3f1a`.

- Instalación en dos proyectos temporales con una copia local del origen Git. `plan` devolvió las preguntas pendientes, las respuestas documentadas completaron el plan y `apply` verificó 25 componentes por proyecto.
- En el proyecto creado con `git init` y en el clonado, se preservaron la raíz, el commit y los remotos del proyecto, así como `AGENTS.md`, OpenSpec y el código propio. La comprobación de identidad funcionó, los hooks quedaron inactivos y una nueva consulta de sync devolvió `current`.
- La consulta a GitHub confirmó `v1.9.0` en `0c20d50da79d182e2bbd632c9e400cb75abf903f`.
- `python3 -B -m unittest discover -s tools/sdlc/tests -v`: 112 pruebas superadas.
- `openspec validate --all --strict`: 8 especificaciones válidas.
- `git diff --check`: correcto.

## Ajuste de la guía a público no técnico

La persona solicitó eliminar del README la referencia al proyecto piloto y añadir una guía visual. La candidata organiza el recorrido en cuatro pasos, añade un diagrama, una tabla de requisitos, opciones desplegables y un mensaje de ejemplo para Codex. La referencia técnica sigue disponible en un desplegable.

SHA-256 del diff actualizado de `README.md` y `docs/sync.md`: `5705a451204916b7ce764d8804cf9d4356e382a9514f76665634fa7462e4b531`.

- Comprobados los enlaces internos, la estructura del diagrama y de los bloques desplegables y la ausencia de menciones al proyecto piloto en el README.
- Ejecutado el bloque actualizado de instalación en un proyecto temporal con una copia local del origen Git. Generó el plan inicial y mostró una ruta válida del instalador. El proyecto conservó su configuración Git.
- `openspec validate --all --strict`: 8 especificaciones válidas. `git diff --check`: correcto.

## Estado

Cero ciclos de corrección consumidos. El recorrido interactivo con Codex queda para la prueba piloto.

La persona aceptó la guía y solicitó guardar, hacer commit, push y cambiar la versión. Se autoriza publicar la candidata documental como `v1.9.1`, un parche que mejora las instrucciones sin cambiar el funcionamiento del instalador.
