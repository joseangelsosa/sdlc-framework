# Framework SDLC Agéntico

## Objetivo

Desarrollar un framework independiente de aplicaciones para generar código desde especificaciones con Codex y OpenSpec. La autonomía es semiautónoma. Una persona asume todas las responsabilidades por defecto y el reparto entre hasta tres se configura explícitamente.

## Trabajo

- Todo cambio del proyecto, incluidos ajustes pequeños de código, documentación o configuración, sigue OpenSpec y las fases SDLC. El tamaño o la importancia aparente nunca autorizan omitir el framework. Ajusta el detalle al alcance y conserva las decisiones y evidencias.
- Si propones omitir el flujo para un cambio concreto, describe la omisión y su motivo, espera autorización expresa de la persona y registra su respuesta y alcance en `.sdlc/` antes de actuar fuera del flujo. El silencio o una respuesta ambigua no autorizan la excepción; la autorización no se extiende a otros cambios.
- Consulta OpenSpec, las skills y el resumen del cambio antes de actuar.
- Presenta alcance e hito. «Continúa», «adelante», «sigue», «avanza» y cualquier expresión inequívoca de aceptación autorizan avanzar al siguiente paso presentado dentro de su alcance. Registra la decisión y continúa sin pedir otra confirmación para el mismo paso.
- Ejecuta las comprobaciones del proyecto y vincula resultados a la candidata. Detente ante alcance ambiguo, efectos inciertos o bloqueos pendientes. El presupuesto predeterminado es de dos ciclos de corrección compartidos.
- Presenta la candidata y sus escenarios para aceptación humana antes de archivar. Registra decisiones, ciclos y evidencias en .sdlc/changes/<id>/.
- Mantén las dependencias de aplicaciones piloto fuera del núcleo. Los hooks permanecen desactivados hasta autorizar su activación.
- Respeta los permisos del entorno. Commit, publicación y despliegue requieren instrucciones específicas.
