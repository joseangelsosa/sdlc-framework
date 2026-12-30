---
name: sdlc-framework-update
description: Consulta y actualiza el Framework SDLC mediante sync. Instala la skill del visor por defecto y permite excluirla por proyecto.
---

# Actualizar el Framework SDLC

Usa `$sync` y su procedimiento de planificación y autorización. Ejecuta `python3 -B tools/sdlc/sync.py plan` desde la raíz y comunica versiones, archivos, conflictos y decisiones pendientes. Si el plan es válido y la persona lo autoriza, aplica su huella mediante `sync.py apply --approve HUELLA`.

La sincronización instala la skill del visor por defecto. Si el proyecto la excluyó, conserva esa decisión. Para excluirla, usa `--visor disable` antes de `plan` y conserva la opción al aplicar el plan autorizado. `--visor enable` revierte la exclusión. La actualización comunica la versión anterior y la nueva cuando cambia la skill incluida.

Al actualizar desde una versión anterior a esta integración, vuelve a ejecutar `sync.py ensure` con la utilidad nueva para completar la instalación si el actualizador anterior no pudo instalarla.

Si hay un conflicto, guarda la copia local fuera de la ruta gestionada. Mueve las personalizaciones a una skill propia con otro nombre. Para una copia gestionada modificada, restaura la versión oficial tras guardar los cambios y vuelve a planificar. Una copia manual requiere retirar su archivo antes de activar la gestión. Las copias manuales se conservan al actualizar con la opción deshabilitada.

El diagnóstico explícito está disponible mediante `python3 -B tools/sdlc/visor_support.py doctor`. Cada Mac prepara la CLI y Tailscale Serve privado por separado.
