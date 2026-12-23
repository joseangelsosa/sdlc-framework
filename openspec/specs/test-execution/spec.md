# test-execution Specification

## Purpose
Permitir que el framework determine si una suite aportó pruebas efectivamente ejecutadas y aplique una política explícita a las omisiones.

## Requirements

### Requirement: Clasificación de comprobaciones
El framework SHALL distinguir suites de comprobaciones genéricas y reconocer invocaciones directas de Python con `-m unittest` sin cambios de configuración.

#### Scenario: Configuración existente
- **WHEN** una comprobación invoca directamente `python3 -m unittest` con sus argumentos
- **THEN** se evalúa como suite de unittest

#### Scenario: Comando genérico
- **WHEN** una comprobación ejecuta un build, linter u otro comando genérico
- **THEN** conserva su evaluación por código de salida

### Requirement: Resultados efectivos
El framework SHALL registrar resultados estructurados de la suite, incluyendo cantidades descubiertas, ejecutadas, superadas, fallidas, omitidas y no ejecutadas cuando exista evidencia suficiente.

#### Scenario: Suite superada
- **WHEN** la suite termina con pruebas efectivas superadas y sin fallos
- **THEN** registra los resultados y permite considerar la comprobación satisfactoria

#### Scenario: Suite vacía
- **WHEN** la suite no descubre pruebas
- **THEN** la comprobación bloquea el avance

#### Scenario: Suite omitida
- **WHEN** todas las pruebas se omiten aunque el comando devuelva cero
- **THEN** la comprobación bloquea el avance

#### Scenario: Pruebas fallidas
- **WHEN** la suite contiene fallos o errores
- **THEN** la comprobación bloquea el avance

#### Scenario: Ejecución incompleta
- **WHEN** faltan resultados interpretables o la ejecución termina sin evidencia completa
- **THEN** se registra evidencia insuficiente y se bloquea el avance

### Requirement: Política de omisiones
El framework SHALL considerar obligatorias las pruebas por defecto y permitir omisiones de pruebas opcionales solo con una política explícita y una justificación registrada.

#### Scenario: Omisión obligatoria
- **WHEN** una prueba sin excepción explícita se omite o no se ejecuta
- **THEN** la comprobación bloquea el avance

#### Scenario: Omisión opcional justificada
- **WHEN** una prueba declarada opcional se omite con justificación configurada y existen pruebas efectivas superadas
- **THEN** la omisión queda registrada con su justificación y no bloquea la comprobación

#### Scenario: Justificación ausente
- **WHEN** una excepción carece de justificación válida
- **THEN** no autoriza la omisión

### Requirement: Cobertura del refinamiento
El framework SHALL derivar pruebas de los escenarios OpenSpec y las decisiones críticas de la ficha aprobada, incluyendo casos positivos, negativos y excepciones pertinentes.

#### Scenario: Regla funcional aprobada
- **WHEN** una decisión crítica define un comportamiento
- **THEN** la matriz de cobertura relaciona la decisión con escenarios y pruebas identificables

#### Scenario: Excepción funcional
- **WHEN** la ficha describe una excepción aplicable
- **THEN** QA identifica el escenario y la prueba que comprueba su resultado

### Requirement: Evidencia de escenarios
El framework SHALL relacionar cada escenario del cambio con identificadores de pruebas efectivamente superadas en la candidata actual.

#### Scenario: Prueba superada
- **WHEN** un escenario tiene una prueba identificada y superada en una suite vigente
- **THEN** la evidencia acredita ese vínculo

#### Scenario: Prueba ausente u omitida
- **WHEN** una prueba vinculada no existe, se omite o pertenece a otra candidata
- **THEN** la cobertura permanece pendiente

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
