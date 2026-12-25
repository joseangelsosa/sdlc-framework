# Reparto de modelos y cuota al iniciar una especificación

## Alcance e hito

La persona solicita Luna para coordinación e implementación, Sol para análisis funcional crítico y QA, Terra para los demás análisis, y la cuota restante de 5 horas y semanal al abrir una especificación nueva.

Hito: actualizar los perfiles y su distribución, dirigir el trabajo al perfil aplicable y añadir el aviso de cuota. Las elecciones válidas de consumidores se conservan. Se confirmó que este entorno puede consultar las ventanas de cuota y que los tres modelos solicitados figuran en el catálogo.

SemVer propuesto: minor. Cero ciclos de corrección consumidos.

## Implementación y revisión

La configuración del framework asigna coordinación e implementación a GPT-6 Luna, análisis habitual y revisión técnica a GPT-6.1 Terra, y análisis funcional crítico y QA a GPT-6.2 Sol. El principal usa las asignaciones del proyecto y la comprobación de política antes de delegar. Se probó una actualización que mantiene los modelos ya autorizados y solicita la elección del perfil nuevo.

La herramienta de cuota devolvió las ventanas de 300 y 10080 minutos. El mensaje de apertura de este cambio indicó 83 % disponible en 5 h y 82 % en la ventana semanal. Las instrucciones cubren la apertura mediante la skill general o mediante definición directa, la ausencia de datos y la reanudación.

Terra revisó la integración y detectó omisiones en la entrada directa. Sol contrastó la matriz y ejecutó las pruebas focalizadas. Se usó un ciclo para aplicar el enrutamiento y el aviso al inicio de definición y adaptar la prueba de personalización de sync a los nuevos valores recomendados. Queda un ciclo disponible.

La disponibilidad del nuevo perfil de análisis funcional y el modelo principal efectivo quedan por verificar en un hilo que cargue los perfiles actualizados. La política y las instrucciones distribuidas ya se contrastaron con el catálogo de este entorno.

## Candidata y comprobaciones

Candidata `3cd9b330aa4ee37f92a9bdd72ebaa6ca2040867f5029866e5660da20c955fca7`. OpenSpec estricto validó el cambio y las ocho especificaciones vigentes. La política de agentes pasó y la suite configurada superó 112 de 112 pruebas sin omisiones. Evidencia en `checks/430531db-ee3e-406e-ab45-3b3627eb5c39.json`, `review.json` y `qa-coverage.json`. Clasificación minor confirmada. 

## Cierre

La persona aceptó la candidata y autorizó commit y push para sync. OpenSpec archivó el cambio en openspec/changes/archive/2026-12-25-reparto-modelos-luna-sol-terra.
