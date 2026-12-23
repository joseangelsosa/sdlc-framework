## ADDED Requirements

### Requirement: Ejecución automática antes del cierre
El framework SHALL ejecutar las comprobaciones configuradas que carezcan de evidencia vigente antes de presentar o cerrar una candidata.

#### Scenario: Evidencia ausente o antigua
- **WHEN** una comprobación configurada no tiene resultados válidos para la candidata
- **THEN** el framework la ejecuta y conserva sus resultados sin solicitar confirmación adicional

#### Scenario: Comprobación fallida o pendiente de conciliar
- **WHEN** una comprobación falla o existe una ejecución sin conciliar
- **THEN** el framework bloquea el cierre y comunica el motivo

#### Scenario: Evidencia vigente
- **WHEN** todas las comprobaciones tienen evidencia válida de la candidata actual
- **THEN** el framework puede continuar sin repetirlas
