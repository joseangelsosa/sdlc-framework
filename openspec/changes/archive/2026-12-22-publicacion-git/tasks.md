# Tareas

## 1. Configuración y skill

- [x] 1.1 Definir configuración opcional y normalización reproducible. Verificar prefijo existente, espacios, nombres inválidos y valores predeterminados.
- [x] 1.2 Crear sdlc-publicar con comprobación del cierre y autorización explícita. Verificar invocación y ausencia de efectos automáticos.

## 2. Inspección y plan

- [x] 2.1 Implementar inspección Git y selección revisable con exclusiones. Probar archivos preparados, rastreados, secretos y temporales en repositorios temporales.
- [x] 2.2 Generar plan sin efectos y revalidarlo antes de ejecutar. Probar cambios de HEAD, selección y destino tras aprobación.

## 3. Proveedores y ejecución

- [x] 3.1 Definir interfaz de proveedor e integrar gh para consulta y creación privada. Probar respuestas simuladas, autenticación fallida y proveedor desconocido.
- [x] 3.2 Implementar commit condicionado, remoto y push autorizado. Probar sin cambios, remoto incompatible, divergencia y ausencia de force con Git y GitHub simulados.
- [x] 3.3 Verificar sincronización y registrar resultados parciales. Probar discrepancia remota y efectos inciertos sin reintentos automáticos.

## 4. Sugerencia y autenticación

- [x] 4.1 Sugerir publicación tras el cierre y conservar el estado local sin confirmación. Verificar instrucciones de cierre y escenarios.
- [x] 4.2 Comprobar autenticación de gh y ofrecer inicio de sesión interactivo. Probar estados simulados y documentar conexión Codex cuando proceda.

## 5. Documentación y comprobación

- [x] 5.1 Documentar configuración, autorización y recuperación con ejemplo Video Studio. Revisar ejemplos y límites de secretos.
- [x] 5.2 Ejecutar validación OpenSpec estricta y comprobaciones del proyecto. Vincular resultados a la candidata y presentar escenarios para revisión.

## 6. Versionado estable opcional

- [x] 6.1 Consultar tags remotos y comparar versiones SemVer numéricamente. Probar ausencia de versiones, etiquetas inválidas, prereleases y v1.9.0 frente a v1.10.0.
- [x] 6.2 Proponer incrementos MAJOR, MINOR y PATCH y permitir clasificación y versión elegida por el responsable. Probar clasificación ambigua, versiones inválidas y elección superior.
- [x] 6.3 Integrar modo ordinario y estable en el plan. Vincular autorización a versión, destino y SHA concreto. Probar ausencia de tags en modo ordinario y plan obsoleto.
- [x] 6.4 Crear y enviar únicamente el tag autorizado sin force. Probar colisiones locales, remotas y concurrentes con repositorios temporales.
- [x] 6.5 Verificar resolución remota al commit esperado, incluidos tags anotados. Registrar versión, commit y resultado. Probar fallos de verificación y publicaciones parciales con conciliación obligatoria.

## 7. Documentación y verificación de la ampliación

- [x] 7.1 Documentar el flujo estable y ordinario y ejemplos de aprobación y recuperación. Verificar que sync y GitHub Releases quedan fuera del flujo.
- [x] 7.2 Ejecutar OpenSpec estricto y las comprobaciones del proyecto. Vincular evidencias a la nueva candidata y presentar los escenarios para aceptación humana.
