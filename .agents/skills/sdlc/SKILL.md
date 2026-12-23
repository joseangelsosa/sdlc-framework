---
name: sdlc
description: Dirige un cambio de software desde una necesidad hasta su cierre usando las fases del framework y OpenSpec.
---

# Entrada al ciclo SDLC

En cada cambio presenta la ficha funcional y solicita validación explícita. Conduce las rondas necesarias con recomendaciones y respuesta libre. Registra la presentación y la respuesta real. Comprueba su vigencia con `refinement --change ID` antes de implementar. Si falta validación, vuelve a definición.

1. Lee AGENTS.md y las instrucciones del proyecto. Identifica la petición y consulta las especificaciones vigentes y los cambios activos de OpenSpec. Usa la raíz del proyecto solicitado.
2. Si el usuario identifica un cambio, comprueba que corresponde a la petición. Si hay varios candidatos pertinentes, presenta sus nombres y pide elegir. Un cambio ajeno no se convierte en el cambio actual por ser el único activo.
3. Si no hay cambio pertinente, utiliza sdlc-definir. Si existe alcance aprobado sin plan, utiliza sdlc-planificar. Si el hito está autorizado, utiliza sdlc-implementar. Si hay candidata, usa sdlc-revisar y, tras la aceptación, sdlc-cerrar. Consulta las decisiones y los archivos antes de avanzar.
4. Presenta el cambio, la fase, el alcance autorizado y el siguiente paso. «Continuar», «continúa», «continua», «sigue» y «avanza» son indicaciones válidas para avanzar al paso presentado cuando su referencia sea inequívoca. También acepta expresiones equivalentes en lenguaje natural. Registra la decisión y sigue el trabajo autorizado.
5. Usa sdlc-implementar para el hito autorizado, sdlc-revisar para contrastar la candidata y sdlc-cerrar después de la aceptación. Conserva las decisiones y resultados en el resumen del cambio.

Una persona responde por todas las decisiones por defecto. Respeta las asignaciones explícitas cuando el proyecto configure más responsables. Mantén los límites de permisos y detén operaciones fuera del alcance.

Al retomar una sesión, consulta `.sdlc/changes/<id>/resumen.md` junto con el estado de OpenSpec y los resultados de `checks/`. El resumen recoge alcance e hito autorizados, decisiones, ciclos de corrección consumidos y referencias a la candidata y sus comprobaciones. Si falta el resumen, reconstruye solo lo que acrediten los archivos y presenta cualquier decisión pendiente. Si cambió la candidata, repite las comprobaciones afectadas antes de aceptar o cerrar.

Al registrar el alcance aprobado, crea ese resumen si aún no existe. Mantén una sección de alcance e hito, otra de decisiones con su referencia y responsable, el número de ciclos consumidos y las referencias a candidata y comprobaciones. Actualízalo al cambiar de fase. Para una sola persona basta identificarla como responsable del proyecto.

Al retomar, consulta también `cycles --change ID` desde la utilidad local cuando exista. Los registros de `corrections/` conservan los ciclos compartidos. Si hay un registro incompleto, concilia el efecto antes de continuar.

Una expresión inequívoca de aceptación autoriza el siguiente paso presentado. Registra la decisión y continúa dentro de ese alcance. No repitas la solicitud de confirmación para el mismo paso.

Al retomar un cambio, ejecuta `python3 tools/sdlc/sdlc.py resume --change ID` si la utilidad está disponible. Si informa ejecuciones pendientes, inspecciona sus efectos y presenta la decisión de conciliación. Registra la decisión humana con `reconcile --change ID --run UUID --note "DECISIÓN"` mediante la misma utilidad. No repitas comandos con efectos inciertos.
