---
name: sdlc-definir
description: Convierte una necesidad de software en un alcance funcional revisable y criterios de aceptación observables.
---

# Definir el cambio

1. Lee la petición, las instrucciones del proyecto y las especificaciones OpenSpec pertinentes. Examina el código necesario para entender el comportamiento actual.
2. Actúa como analista funcional. Prepara una ficha con objetivo, alcance y exclusiones, actores, reglas de negocio, datos, excepciones y escenarios observables según corresponda. Identifica riesgos y fuentes.
3. Contrasta cada duda con el código, las instrucciones y OpenSpec. Registra las reglas confirmadas y su fuente. Clasifica como crítica una decisión que cambie el comportamiento necesario o impida definir criterios de aceptación.
4. Agrupa las preguntas independientes. Para cada una explica su efecto, ofrece opciones concretas y coloca primero la recomendada con su motivo cuando exista fundamento. Añade ` (recomendado)` al final del texto visible de esa opción. Usa exactamente ese texto en las opciones del selector interactivo y en las opciones escritas en la conversación. La etiqueta debe aparecer en la respuesta seleccionable, también al aprobar la ficha. Conserva el mismo texto en `opciones` y `recomendacion` del registro de versión 3. Puedes preparar los textos con `python3 tools/sdlc/sdlc.py format-options --option "A" --option "B" --recommended "A"` y copiar su lista al selector. Si no hay fundamento, no marques ninguna opción. Permite siempre una respuesta libre. Usa la entrada interactiva disponible o presenta las opciones en conversación. Si falta fundamento, explica qué información necesitas.
5. Incorpora las respuestas a la ficha y registra las rondas en `.sdlc/changes/<id>/refinement.json` al preparar el cambio. Revisa las dudas nuevas hasta resolver las críticas. Conserva las preguntas, opciones, recomendaciones y respuestas.
6. Presenta siempre la ficha completa, los escenarios y las exclusiones. Solicita validar la propuesta o corregirla con opciones concretas y respuesta libre. Marca la opción de aprobación fundamentada con ` (recomendado)` en el texto seleccionable. Registra la respuesta literal y la referencia a la presentación. Si la persona corrige algo, actualiza la ficha y vuelve a presentarla. Recupera las decisiones previas cuando se retome un cambio.

Mantén la definición en la conversación hasta disponer de aprobación para preparar el cambio. Conserva después la ficha aprobada en el registro del cambio. Evita modificar código durante esta fase.
