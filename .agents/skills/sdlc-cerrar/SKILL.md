---
name: sdlc-cerrar
description: Cierra un cambio OpenSpec aceptado y conserva sus resultados y decisiones.
---

# Cerrar el cambio

1. Identifica el cambio y la versión aceptada. Comprueba que la decisión humana corresponde a esa versión y que no hay cambios relevantes posteriores.
2. Consulta tareas, resultados y hallazgos. Si falta una verificación o hay un bloqueo, vuelve a la fase correspondiente.
3. Valida el cambio con OpenSpec. Sincroniza las especificaciones y archiva mediante las operaciones nativas disponibles.
4. Comprueba el archivo resultante y conserva las referencias a decisiones y resultados. Presenta el cierre a la persona.

La instrucción de continuar desde la aceptación presentada habilita este cierre. Commit, push y despliegue se gestionan por separado.

Conserva en `.sdlc/changes/<id>/resumen.md` la decisión de aceptación, la candidata aceptada y la ruta del archivo OpenSpec.

Tras la aceptación humana inequívoca, registra la expresión recibida con `python3 tools/sdlc/sdlc.py gate --change ID --accept "EXPRESIÓN" --candidate HUELLA`, usando la huella presentada. Ejecuta `gate --change ID --require-accepted` mediante la misma utilidad antes de archivar. Si falla, concilia los motivos y detén el archivo. No solicites otra confirmación para la misma aceptación.

Después de un cierre correcto, ejecuta `python3 tools/sdlc/publication.py suggest --change ID` y presenta el destino sugerido. Sugiere la publicación Git opcional mediante sdlc-publicar. Explica que, sin confirmación o ante un rechazo, el repositorio permanecerá local. No crees remotos ni ejecutes push al cerrar. Si la persona confirma su intención de publicar, inicia la preparación de la publicación y presenta el plan para autorizar sus efectos concretos.
