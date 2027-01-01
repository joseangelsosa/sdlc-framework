# visor-skill Specification

## Purpose
TBD - created by archiving change integrar-ver-prueba-en-directo. Update Purpose after archive.

## Requirements

### Requirement: Procedencia verificable
El framework SHALL distribuir la skill oficial fijada por repositorio, tag, commit, contrato y huella, generada desde la fuente sin edición manual.

#### Scenario: Importación fijada
- **WHEN** mantenimiento importa la entrega oficial v0.1.0
- **THEN** los bytes coinciden con el archivo del commit fijado y la procedencia queda registrada

### Requirement: Activación opcional
El framework SHALL instalar la skill al sincronizar por defecto. El consumidor SHALL poder deshabilitar su gestión y volver a habilitarla mediante un plan autorizado.

#### Scenario: Instalación mediante sync
- **WHEN** un proyecto instala o actualiza sin seleccionar una exclusión
- **THEN** sync instala la skill oficial sin instalar dependencias del visor

#### Scenario: Consumidor sin visor
- **WHEN** un proyecto deshabilita la gestión de la skill y vuelve a sincronizar
- **THEN** conserva la exclusión y continúa funcionando sin la copia gestionada

#### Scenario: Activación y retirada
- **WHEN** se autoriza habilitar y después deshabilitar una skill gestionada sin cambios locales
- **THEN** se instala y después se retira la copia verificada y se registra la selección

### Requirement: Compatibilidad de la CLI
La skill SHALL comprobar en cada ejecución, incluida la primera, la disponibilidad de la CLI, el contrato 1 y Tailscale Serve privado mediante `visor-pruebas integrate doctor`. El diagnóstico no inicia vídeo ni altera la red.

#### Scenario: Primera ejecución sin Tailscale preparado
- **WHEN** la persona invoca la skill por primera vez y falta Tailscale, la conexión o Serve privado
- **THEN** la skill comunica el requisito pendiente y remite a la guía oficial antes de abrir una sesión

#### Scenario: CLI ausente o incompatible
- **WHEN** falta la CLI, el contrato difiere o falta Tailscale privado
- **THEN** se informa del requisito y de la guía oficial sin instalar ni configurar nada

#### Scenario: Diagnóstico compatible
- **WHEN** la CLI responde con contrato 1 y capacidades requeridas y Tailscale privado disponible
- **THEN** se informa de compatibilidad sin abrir una sesión

### Requirement: Actualización sin efectos externos
El framework SHALL evitar ejecutar la CLI, modificar Tailscale o abrir vídeo durante plan, apply y ensure.

#### Scenario: Sincronización de una skill activa
- **WHEN** se planifica o aplica una entrega con la opción activa
- **THEN** solo se gestionan archivos y registro, sin ejecutar la CLI ni modificar la red

### Requirement: Guía del directo desde el móvil

El README SHALL explicar la skill ver-prueba-en-directo junto a la revisión móvil, sus requisitos y los límites del directo.

#### Scenario: Solicitar una prueba en directo
- **WHEN** la persona consulta la sección móvil
- **THEN** encuentra un ejemplo natural para solicitar una prueba web en directo, la CLI y Tailscale privado requeridos y el enlace a la guía de configuración

#### Scenario: Alcance del directo
- **WHEN** la persona compara capturas y directo
- **THEN** el README explica que el visor muestra una pestaña web dedicada mediante un enlace privado y no comparte ventanas nativas
