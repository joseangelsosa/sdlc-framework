---
name: sync
description: Inicializa, adopta y sincroniza los componentes del Framework SDLC desde sus versiones estables Git.
---

# Sincronizar el Framework SDLC

En los proyectos consumidores del framework, mantén las personalizaciones fuera de los componentes gestionados por sync, incluidos los archivos de las skills SDLC. Consulta `tools/sdlc/framework-manifest.json` y el registro `.sdlc/framework.lock.json` para identificar esos archivos. No los edites para adaptar el flujo a un proyecto concreto. Las modificaciones locales pueden provocar conflictos y perderse al sustituir el componente durante una actualización. Registra las reglas propias en el `AGENTS.md` del proyecto o en una skill propia con nombre distinto y archivos ajenos al inventario gestionado. Las mejoras generales del framework deben realizarse en su repositorio de origen para distribuirlas mediante sync.

Al informar del resultado de la incorporación, adopción o actualización, recuerda esta regla al proyecto consumidor.

1. Ejecuta `python3 -B tools/sdlc/sync.py plan` desde la raíz del proyecto. Si falta la utilidad, sigue la incorporación inicial documentada en el repositorio del framework.
2. Si el resultado es `current`, informa que está actualizado y termina sin escrituras.
3. Para una instalación anterior sin registro, solicita el commit de origen si aún no consta. Ejecuta `python3 -B tools/sdlc/sync.py --adopt SHA_COMPLETO plan` y presenta las diferencias. La adopción registra únicamente componentes verificados.
4. Presenta versión, commit, novedades, operaciones y conflictos del plan. Si hay conflictos, detente y solicita su resolución explícita. Conserva los archivos locales.
5. Solicita autorización expresa para el plan concreto. Tras recibirla, ejecuta `python3 -B tools/sdlc/sync.py apply --approve HUELLA`, conservando los mismos argumentos globales del plan, incluidos origen y adopción cuando correspondan.
6. Si el plan quedó obsoleto, presenta uno nuevo para autorización. Tras adoptar, consulta el plan de actualización por separado. Informa del resultado y del registro verificado.

No actives hooks, instales dependencias ni ejecutes commits, publicaciones o despliegues.
