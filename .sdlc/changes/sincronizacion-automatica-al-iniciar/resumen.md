# Sincronización automática al iniciar

## Alcance e hito

La persona solicita comprobar y actualizar el framework al iniciar la primera skill para evitar la sincronización manual. La autorización cubre planes completos sin conflictos ni decisiones pendientes. No incluye publicación ni despliegue.

## Decisiones

Se reutiliza `.sdlc/framework.lock.json` como registro de versión. `ensure` aplica el plan verificado y conserva las protecciones de sync. Los conflictos y las decisiones pendientes requieren intervención. Si el origen no está disponible y existe un registro válido, se informa y se conserva la instalación.

El proyecto de origen se identifica con `framework_development` en su configuración para conservar el árbol de desarrollo. Las instrucciones indican comprobar una vez por tarea y volver a leer las skills tras actualizar.

## Revisión funcional

La revisión de los artefactos no encontró dudas pendientes. Se proponen cambios de versión menor por añadir la actualización automática al flujo público.

## Candidata para aceptación

Huella `5d6de083ea6410501b9705589ed37672a841ceebe6a6737868aa1e1ed2bbd0ea`. OpenSpec estricto válido y puerta SDLC lista. La comprobación `checks/1f59db22-b236-4760-87f7-6253bbe3ebe8.json` acredita 123 pruebas superadas sin omisiones.

Se verificaron instalación, versión actual, actualización, conflictos, configuración pendiente, fallo remoto y protección del repositorio de origen. Las pruebas usan repositorios Git temporales y simulan el fallo remoto. La invocación por Codex se revisó mediante las instrucciones distribuidas.

La persona aceptó la candidata y solicitó guardar, hacer commit, push y publicar una versión estable. Se archivó OpenSpec en `openspec/changes/archive/2026-12-29-sincronizacion-automatica-al-iniciar`. Se propone `v1.11.0` por la nueva sincronización automática compatible. Los consumidores con una skill anterior deberán incorporar esta versión una vez mediante sync.
