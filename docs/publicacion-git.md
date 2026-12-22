# Publicación Git opcional

La publicación se invoca explícitamente después del cierre SDLC. Cerrar un cambio nunca publica el proyecto. El propio framework también requiere autorización específica para sus efectos Git.

## Configuración

Añade el bloque opcional a `.sdlc/project.json`, conservando las demás claves.

```json
{
  "publication": {
    "provider": "github",
    "prefix": "framework-sdlc-",
    "project_name": "Video Studio",
    "visibility": "private",
    "remote": "origin",
    "branch": "main",
    "exclude": ["scratch/*"]
  }
}
```

El nombre resultante es `framework-sdlc-video-studio`. Si el nombre ya empieza por el prefijo, se conserva. Sin nombre se usa el directorio raíz. `owner` es opcional y permite indicar una organización o cuenta. Por defecto se usa la cuenta autenticada de `gh`. La integración admite repositorios privados. Las exclusiones usan patrones de ruta de Python y se aplican antes del commit.

## Sugerencia y autenticación

Tras cerrar el cambio, el framework sugiere publicar con `suggest --change ID`. Esta consulta es local. Si la persona rechaza o no confirma, el repositorio permanece local y no se crea ningún remoto.

Cuando confirma su intención de publicar, ejecuta:

```sh
python3 tools/sdlc/publication.py authenticate --confirm-publication
```

Si falta la sesión de GitHub, `gh` ofrece el inicio de sesión en el navegador. Si se cancela o falla, la publicación se detiene. Si una operación requiere el conector GitHub de Codex, conecta la cuenta desde la configuración de conexiones de Codex. Esa conexión y la sesión de `gh` se gestionan por separado. Nunca compartas tokens en el chat.

## Procedimiento

Se requieren Git, Python 3 y `gh` autenticado con permisos para el destino. La rama local debe coincidir con la configurada. Sustituye `ID` por el identificador de un cambio archivado con aceptación registrada.

```sh
python3 tools/sdlc/publication.py plan --change ID --message "Initial commit"
```

Revisa destino, cuenta, archivos seleccionados y excluidos, acciones y huella. La inspección consulta el proveedor y las referencias remotas sin escribir en Git ni en GitHub. Los detectores de secretos son limitados. Revisa el contenido antes de autorizar. Una exclusión no elimina archivos del historial. Si el historial contiene archivos detectados o excluidos, el plan se bloquea para que se revise por separado.

Tras recibir autorización explícita para las acciones del plan:

```sh
python3 tools/sdlc/publication.py publish --change ID --message "Initial commit" --approve HUELLA
```

Se prepara la selección del árbol de trabajo, se crea un commit si hay cambios y se crea el remoto privado si falta. Se publica la rama sin force y se compara la referencia remota con el commit enviado. La utilidad desactiva hooks Git para sus escrituras. Un remoto incompatible, divergencia o autenticación fallida detienen el flujo. Si falta el objeto de una referencia remota localmente, inspecciona el remoto y actualiza las referencias antes de volver a planificar.

## Recuperación

El diario se guarda en `.sdlc/local/publications/`. Ante un fallo, inspecciona `pending.json`, el estado Git y el repositorio remoto. Una acción pudo completarse antes del error. Después de la conciliación humana registra la decisión sin repetir operaciones.

```sh
python3 tools/sdlc/publication.py reconcile --note "Efectos inspeccionados y decisión acordada"
```

Genera un plan nuevo antes de continuar. Mantén `.sdlc/local/` ignorado por Git. Los adaptadores implementan consulta de identidad, inspección, creación, URL y validación de URL. El núcleo coordina Git y las autorizaciones.

## Versiones estables opcionales

La publicación ordinaria conserva el flujo anterior y no crea tags. Para preparar una versión estable, publica primero el código si aún hay cambios sin commit. Después revisa un plan vinculado al SHA concreto.

```sh
python3 tools/sdlc/publication.py plan --change ID --message "Initial commit" --stable --kind minor
```

La propuesta consulta los tags del remoto y compara versiones numéricamente. `--kind` admite `major`, `minor` y `patch`. Sin clasificación explícita se intentan interpretar mensajes convencionales `feat:`, `fix:` y cambios incompatibles. Ante ambigüedad se solicita la clasificación. Sin versiones estables se calcula el incremento desde 0.0.0.

El responsable puede elegir una versión superior mediante `--version v1.0.0`. Si modifica la propuesta, genera el plan con esa versión y revisa la versión, el destino y el commit.

```sh
python3 tools/sdlc/publication.py plan --change ID --message "Initial commit" --stable --kind minor --version v1.0.0
```

Para autorizar ese plan concreto:

```sh
python3 tools/sdlc/publication.py publish --change ID --message "Initial commit" --stable --kind minor --version v1.0.0 --approve HUELLA
```

La versión y las opciones deben coincidir con las del plan aprobado. El tag se envía sin force y se verifica su resolución al commit. Ante colisión, envío parcial o resultado incierto, inspecciona el diario y concilia antes de repetir. La recuperación no elimina ni desplaza tags existentes. No se crean GitHub Releases. FW-01 y sync quedan fuera de este flujo.
