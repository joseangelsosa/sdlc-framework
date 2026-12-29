## Contexto

La entrada SDLC describe las fases, pero no establece explícitamente que todo cambio debe usarlas. El AGENTS.md del framework y la skill distribuida deben expresar la misma regla.

## Decisión

La sesión principal inicia o retoma el cambio OpenSpec y conserva las evidencias en .sdlc/changes/ID. La clasificación de tamaño puede ajustar el detalle de los artefactos, pero nunca autoriza omitir fases. Si propone una excepción, describe el cambio y el alcance de la omisión, espera autorización expresa y registra la respuesta y su motivo en .sdlc antes de actuar fuera del flujo. Una autorización no cubre cambios posteriores.

## Distribución

La skill de entrada gestionada por sync comunica la regla a consumidores. AGENTS.md y la guía de adopción la explican sin sustituir las reglas propias del proyecto. Las autorizaciones de commit, publicación y despliegue siguen siendo independientes.
