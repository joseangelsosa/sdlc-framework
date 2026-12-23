# Diseño

La política distribuida en `tools/sdlc/model-policy.json` identifica modelos permitidos, asignaciones y plazo de revisión. La configuración de Codex y los perfiles deben coincidir con ella. La utilidad verifica esa correspondencia y registra el modelo efectivo solo cuando hay evidencia del entorno.

Sol se usa para la sesión principal y la revisión técnica. Luna se usa para QA de alcance definido. La sesión puede escalar una revisión compleja a Sol. Astra queda fuera de los modelos permitidos. La política se revisa periódicamente contra el catálogo y las condiciones de coste disponibles.

La configuración del cliente puede recibir overrides externos. La comprobación local acredita la configuración del proyecto y las solicitudes registradas. El modelo servido requiere evidencia del proveedor.
