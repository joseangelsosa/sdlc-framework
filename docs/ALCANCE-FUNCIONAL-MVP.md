# Referencia del alcance aprobado

Copia de PROPUESTA-ALCANCE-MVP.md del repositorio sdlc-framework-evaluation, base e77a374. Las referencias históricas relativas se resuelven en ese repositorio. Los cambios vigentes se gestionan con OpenSpec.

# Propuesta de alcance funcional del MVP · Framework SDLC Agéntico

**Alcance funcional aprobado con ajustes del usuario.** La investigación EV-01 a EV-05 está cerrada con reservas. El diseño técnico fue aprobado con simplificaciones y existe un kit local pendiente de validación.

## 1. Objetivo y límites

**Orientación aprobada:** dirigir cambios de software mediante lenguaje natural desde las interfaces nativas de Codex, con OpenSpec como base de especificaciones, agentes y skills especializados, controles deterministas y decisiones humanas explícitas. El framework será independiente de aplicaciones y tecnologías concretas.

**Alcance propuesto:** gestionar localmente un cambio identificado desde la necesidad hasta su aceptación y cierre documental. El usuario podrá consultar alcance, estado, evidencias, bloqueos y decisiones pendientes y retomar el cambio desde los archivos versionados. El proceso técnico podrá avanzar dentro de un alcance aprobado.

Quedan fuera una interfaz conversacional propia, ejecución cloud, despliegue, publicación remota, autonomía sin supervisión y una plataforma multiusuario. Commit, push y merge no forman parte del recorrido automático. La forma de aprobar operaciones Git futuras queda pendiente. No se propone un coordinador externo obligatorio.

**Piloto previsto:** Video Studio será un proyecto independiente. Python, NiceGUI y FFmpeg son candidatos para esa aplicación; imágenes y guiones procederán de herramientas externas y el audio se importará inicialmente. Kokoro TTS podrá evaluarse después en esa aplicación. Ninguna de estas dependencias, contratos de contenido o decisiones entra en el núcleo del framework.

## 2. Ciclo de desarrollo aprobado

| Fase | Resultado y condición de avance |
| --- | --- |
| Definir | Identificar necesidad, límites, riesgos y criterios de aceptación; la persona aprueba el alcance. |
| Planificar | Preparar el cambio OpenSpec con requisitos, diseño cuando proceda y tareas verificables; presentar el hito y obtener autorización de implementación. |
| Implementar | Construir el hito autorizado, ejecutar verificaciones y registrar cambios y resultados. Corregir hallazgos dentro de alcance y presupuesto. |
| Validar | Revisar técnicamente y contrastar escenarios funcionales con evidencia de la versión candidata. Presentar resultados y pendientes para aceptación humana. |
| Aceptar | La persona verifica los escenarios acordados y acepta o devuelve el cambio con motivos. Un resultado técnico verde no equivale a aceptación. |
| Cerrar | Tras aceptación de esa versión y verificaciones completas, sincronizar y archivar el cambio OpenSpec y dejar el cierre trazable. Publicar queda fuera. |

Las fases pueden volver a una anterior. Si cambian requisitos, riesgo o hito, se presenta el alcance actualizado. Una indicación expresa de continuar autoriza el siguiente paso identificado dentro de ese alcance.

## 3. Roles y responsabilidades

| Rol | Responsabilidad |
| --- | --- |
| Persona responsable | Aprobar alcance e hito, resolver decisiones de riesgo y aceptar la versión probada. |
| Coordinador en Codex | Identificar el cambio, consultar estado y autorizaciones, dirigir tareas y presentar resultados y paradas. |
| Constructor | Modificar solo el alcance autorizado, ejecutar comprobaciones y entregar evidencia. |
| Revisor técnico | Revisar la candidata contra requisitos y riesgos técnicos; informar hallazgos sin corregir. |
| QA funcional | Derivar escenarios de requisitos y riesgos y contrastar cobertura y evidencia; informar vacíos sin aceptar el producto. |
| Controles deterministas | Comprobar condiciones observables, registrar resultados y detener el avance cuando corresponda. No emiten juicios de producto. |

Por defecto una sola persona asume todas las responsabilidades humanas. La asignación a varias personas se configura explícitamente cuando el proyecto lo requiera. Los roles describen funciones y no exigen personas distintas. Codex puede apoyar varias funciones en la misma sesión o utilizar agentes especializados según la configuración del proyecto. La revisión técnica y funcional se distingue en sus resultados. La independencia de instrucciones no acredita aislamiento técnico. Si una operación requiere confinamiento y este no puede verificarse, se detiene esa operación.

## 4. Aprendizajes de LabDesk

La referencia principal es `LabDesk/docs/validacion/lab19/cierre-experimental.md` (rutas relativas al repositorio independiente). LAB-19 cerró parcialmente: se observaron coordinación, dos ciclos compartidos y paradas, pero ninguna PoC limpia llegó a `ready_for_human` con una sola autorización. La candidata con 48 pruebas y build correctos aún tuvo hallazgos. No se ha reejecutado LabDesk.

| Capacidad candidata | Contraste con código y disposición propuesta |
| --- | --- |
| Catálogo y entrada/salida de fases | `.agents/skills/labdesk-sdlc/references/catalogo.md` distingue selección, aprobaciones y continuidad. Reutilizar el patrón; adaptar nombres y excluir la fase de publicación automática. |
| Revisión y QA | `.agents/skills/qa-funcional/SKILL.md` diferencia prueba escrita, ejecutada y superada, escenarios y límites. Reutilizar el procedimiento genérico, sin roles ni reglas de la aplicación. |
| Autorización ligada al alcance | `scripts/lab19_controls.py` compara revisión, base, rutas, operaciones y caducidad; `lab19_approval_store.py` conserva un registro privado. Evaluar el concepto y sus negativos. La custodia y la firma dependen de una frontera externa real. |
| Mediación | `scripts/lab19_operation_guard.py` valida antes del despacho. Reutilizar la idea de lista permitida; el guard no intercepta llamadas directas. Las sondas de `controles-hito2/resultado.md` respaldan restricciones solo en el entorno probado. |
| Estado y recuperación | `scripts/lab19_journal.py` persiste eventos y comprueba el último checkpoint; la auditoría señala duplicados y retrocesos. Diseñar requisitos de recuperación y de efecto incierto antes de reutilizar código. |
| Corrección y gates | `scripts/lab19_hito3.py` vincula candidatas, informes y ciclos; el cierre documenta fallos históricos de clasificación, timeout y cobertura. Adoptar la vinculación a versión y límites compartidos como candidatos; no trasladar el coordinador ni sus gates específicos. |

La revisión fue estática de los archivos indicados y de los informes de cierre y revisión técnica/QA. No acredita reutilización directa ni garantiza aislamiento en este proyecto. El informe de revisión técnica de Hito 2 recoge defectos corregidos y límites; el cierre posterior distingue pruebas reales y simuladas. El piloto `codex exec` de LabDesk fue negativo como coordinador completo; se observó su uso como ejecutor supervisado. No copiar arquitectura, dependencias, identidades ni configuración de LabDesk.

## 5. Capacidades nativas y evidencia

| Capacidad | Evidencia y uso propuesto |
| --- | --- |
| Agentes Codex | EV-01B: invocación por identidad, hallazgo, corrección y prueba en ejemplo sintético. El revisor pudo escribir el señuelo. Usar roles especializados con permisos efectivos comprobados cuando sean necesarios. |
| Skills y AGENTS.md | EV-05: continuidad práctica y skill local comunicada; no se acreditó su invocación independientemente ni la de skills OpenSpec. Usar instrucciones versionadas y skills para procedimientos; comprobar descubrimiento en cada entorno. |
| Hooks | EV-03-HOOKS: SessionStart, PreToolUse, PostToolUse y Stop observados con IDs; denegación de una sonda y límite de continuación probados. `exit_code: null` limita PostToolUse. Usarlos para comprobaciones acotadas donde haya cobertura; no son una barrera universal. |
| OpenSpec | EV-04: estado JSON, dependencias, validación estructural, tareas y archivo probados con 1.14.1. Usarlo para especificaciones y cambios. Las casillas no prueban ejecución; `archive --yes` no acredita aprobación. Skills Codex documentadas, no probadas en EV-04/05. |
| SDK | EV-02/02B/02C y piloto histórico EV-03: continuidad, salida estructurada y flujo sintético observados; aislamiento del revisor en su turno inconcluyente y arranque anidado fallido en el sandbox probado. Reservar SDK para una necesidad demostrada que las interfaces nativas no cubran. |
| Interfaces | EV-05: el usuario comunicó continuidad CLI, VS Code, Desktop y móvil Remote al Mac; hashes comunicados coincidentes. No acredita identidad de proceso ni hooks, agentes personalizados o aprobación efectiva entre interfaces. |

La CLI consultada en esta consolidación informó 0.179.0 y OpenSpec 1.14.1. EV-02 usó SDK 0.177.4; EV-03-HOOKS no acredita versión exacta durante runtime. Documentación consultada: [Codex: agentes](https://learn.chatgpt.com/docs/agent-configuration/subagents), [skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [hooks](https://learn.chatgpt.com/docs/hooks) y [OpenSpec: herramientas](https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md). La documentación vigente describe posibilidades; las observaciones locales se limitan a las versiones y escenarios de cada informe.

## 6. Intervención humana y autonomía

**Aprobado como orientación:** primera modalidad candidata semiautónoma, con aprobaciones de alcance y aceptación y condiciones explícitas de parada.

La persona revisa el alcance y el hito antes de implementar. Una indicación expresa de continuar permite avanzar al siguiente paso presentado y registra la decisión. Si se presenta la aceptación de una versión identificada, continuar expresamente confirma esa aceptación y permite el cierre cuando se cumplan las verificaciones. No se solicita una segunda confirmación para el mismo paso.

Dentro del alcance autorizado, el coordinador puede encadenar construcción, comprobaciones, revisión y correcciones limitadas. El máximo funcional aprobado es de dos ciclos de corrección compartidos. Su configuración técnica queda pendiente. La persona responsable puede asumir las decisiones de todas las funciones. Cuando el paso o la versión sean ambiguos, se identifica la decisión pendiente. Las restricciones de permisos y los fallos de validación siguen aplicando.

La aceptación puede incluir una prueba de uso guiada cuando el requisito lo exija. Si cambia la candidata tras la aceptación, se repiten las comprobaciones y decisiones afectadas. Se registra la instrucción humana y el alcance al que se refiere.

## 7. Validación y parada

Antes de actuar se comprueban identidad del cambio, revisión aprobada, base, alcance, vigencia y operaciones permitidas. Las verificaciones configuradas se ejecutan y se registra su resultado real, código de salida y candidata. Revisiones y aceptación deben referirse a la misma versión. Las comprobaciones estructurales OpenSpec, pruebas de software y revisión semántica se registran por separado.

Parar ante autorización ausente o divergente, operación fuera de alcance, aislamiento insuficiente, cambio concurrente de candidata, fallo no atribuible, evidencia ausente, efecto incierto tras interrupción o presupuesto agotado. Los fallos atribuibles y corregibles dentro del alcance pueden consumir un ciclo; no se reinicia el presupuesto al reanudar. Un gate verde no elimina hallazgos relevantes. El cierre requiere aceptación humana de la versión y ninguna condición bloqueante pendiente. La indicación expresa de continuar ante la aceptación presentada cumple esa decisión.

## 8. Persistencia y trazabilidad

`AGENTS.md` conservará instrucciones y contexto estable; OpenSpec mantendrá requisitos, cambios, tareas y archivo. Se propone registrar por cambio las decisiones humanas, alcance autorizado, base y candidata, evidencias de comandos y revisiones, estado y ciclos consumidos. Los registros deben permitir reconstruir la decisión tras reiniciar sin depender de la conversación. Distinguir resultados observados de afirmaciones del agente y conservar referencias a versiones y fechas.

El diseño técnico aprobado utiliza un resumen local por cambio y verificaciones de la candidata. Las garantías adicionales de custodia quedan para una ampliación si se necesitan. No guardar secretos ni transcripciones innecesarias. Las métricas disponibles incluirán invocaciones, modelo solicitado, esfuerzo, modelo efectivo solo con evidencia y uso observado; tokens no equivalen a coste o cuota.

## 9. Criterios de aceptación del MVP

1. En un repositorio local de demostración, una petición en lenguaje natural produce una propuesta y un cambio OpenSpec identificable; se puede revisar y aprobar su alcance y un hito antes de modificar código.
2. Un hito autorizado recorre construcción, comprobaciones y revisión; los resultados enlazan requisitos, versión candidata, comandos y evidencias. Un fallo reproducible permite una corrección dentro del presupuesto aprobado.
3. Casos negativos muestran parada sin avance ante alcance alterado, autorización ausente o caducada, resultado incierto y límite de ciclos. Las restricciones técnicas necesarias se comprueban con sondas independientes del texto del agente.
4. Una candidata con pruebas verdes y un hallazgo bloqueante no se ofrece como aceptable. Una candidata válida se presenta con escenarios y evidencia; solo la aceptación humana de esa versión habilita el cierre documental.
5. Tras interrumpir y reabrir, se recuperan cambio, autorizaciones, evidencias, ciclos y próximo paso; un efecto sin confirmar exige conciliación humana. El archivo conserva la trazabilidad del cambio aceptado.
6. CLI, VS Code, Desktop y móvil Remote al equipo local permiten consultar y retomar el recorrido ensayado; registrar versiones y verificar por separado descubrimiento de skills, hooks y puntos de aprobación donde se requieran. Si falta evidencia, declarar el límite y no habilitar autonomía en esa vía.
7. El recorrido no depende de Video Studio ni de una pila concreta; las verificaciones se configuran para cada proyecto. Se documentan invocaciones y métricas disponibles sin inventar modelo efectivo ni coste.

El diseño técnico definirá cómo medir estos criterios y qué evidencia será suficiente en cada entorno. Se comprobará también el recorrido con una sola persona responsable y la configuración de responsabilidades adicionales.

## 10. Decisiones pendientes y riesgos

Quedan por decidir la configuración de revisiones según riesgo, la configuración del presupuesto de corrección, el mecanismo de registro de decisiones, la fuente de estado, los controles de aislamiento, la cobertura de hooks y la necesidad eventual del SDK. El diseño deberá resolver cómo impedir operaciones fuera de alcance con permisos efectivos; instrucciones y hooks por sí solos no lo demuestran. También quedan pendientes recuperación ante efectos inciertos, compatibilidad de versiones y controles entre interfaces.

El usuario aprobó el alcance funcional con la asignación de responsabilidades a una sola persona por defecto y el avance ante una indicación expresa de continuar. El [diseño técnico](DISENO-TECNICO-MVP.md) está aprobado con simplificaciones y el [kit local](framework-mvp/) está preparado para validación. La publicación, instalación de herramientas y actuaciones en Video Studio o LabDesk requieren autorización específica.

## Referencias de evaluación

- [EV-01](EV-01-resultados.md) y [EV-01B](EV-01B-resultados.md): agentes y permisos.
- [EV-02B](ev02-sdk/EV-02B-resultados.md), [EV-02C](ev02-sdk/EV-02C-aislamiento-resultados.md), [piloto](ev02-sdk/EV-03-piloto-resultados.md) y [validación](ev02-sdk/EV-03-validacion-coordinador.md): SDK y límites.
- [EV-03-HOOKS](ev03-hooks/EV-03-HOOKS-resultados.md): eventos y evidencia runtime.
- [EV-04](ev04-openspec/EV-04-resultados.md) y [inventario](ev04-openspec/EV-04-inventario.md): OpenSpec.
- [EV-05](ev05-interfaces/EV-05-resultados.md) y [evidencia comunicada](ev05-interfaces/EV-05-evidencia-comunicada.md): interfaces.
- LabDesk: `docs/validacion/lab19/cierre-experimental.md`, `controles-hito2/revision-tecnica.md`, `controles-hito2/qa-report.md` y `codex-exec-evaluacion/resultado.md` bajo `docs/validacion/lab19/`. Referencias al repositorio independiente, consultado en lectura.
