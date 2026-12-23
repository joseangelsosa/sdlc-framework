# Diseño

Una operación local comprueba la evidencia vigente y ejecuta las comprobaciones configuradas pendientes. Los fallos y ejecuciones sin conciliar bloquean el cierre.

El registro de actividad conserva eventos por invocación en el directorio del cambio. La sesión anuncia cada agente y registra su inicio y fin. Los perfiles de Codex aportan el modelo solicitado cuando está configurado. El modelo efectivo queda vacío si el entorno no aporta evidencia identificable. La sesión principal puede realizar una fase sin invocar un subagente.
