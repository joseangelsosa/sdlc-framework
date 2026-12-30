# Skill del visor de pruebas

El framework distribuye una copia generada de `ver-prueba-en-directo` desde el [repositorio oficial](https://github.com/joseangelsosa/visor-pruebas-directo). La entrega inicial fija v0.1.0, contrato 1 y el commit y las huellas registrados en `tools/sdlc/visor_bundle.py`. El visor y su CLI se mantienen en el repositorio oficial.

## Instalación y exclusión

Desde la raíz del consumidor, actualiza el framework con `$sdlc-framework-update` o `$sync`. Sync instala la skill automáticamente. Si la versión anterior del actualizador desconoce la ruta de la skill, ejecuta de nuevo `python3 -B tools/sdlc/sync.py ensure` con la utilidad recién instalada. La entrada SDLC también completa la migración al iniciar la siguiente tarea.

Para excluir la skill de un proyecto, revisa y autoriza el plan siguiente.

```sh
python3 -B tools/sdlc/sync.py --visor disable plan
python3 -B tools/sdlc/sync.py --visor disable apply --approve HUELLA
```

La retirada comprueba la huella y conserva los archivos vecinos. La exclusión se conserva al sincronizar. Usa `--visor enable` en ambos comandos para volver a habilitar la skill. Una copia manual queda intacta mientras la gestión esté deshabilitada.

Si hay un conflicto, guarda la copia local fuera de la ruta gestionada. Puedes conservar las personalizaciones en una skill propia con otro nombre. Para una copia gestionada modificada, restaura la copia oficial de la versión registrada después de guardar los cambios. Para una copia manual, retírala de la ruta antes de habilitar. Repite el plan y revisa sus operaciones.

## Actualizar

`$sdlc-framework-update` usa `sync.py plan`. El campo `visor_update` comunica las versiones incluidas, las rutas afectadas y la selección. La actualización automática `ensure` comunica la misma información al aplicar. Si los bytes coinciden, no se reescribe la skill. Una nueva versión del visor estará disponible cuando se incluya en una entrega del framework. Un aviso anterior requeriría consultar el repositorio privado desde un mecanismo adicional.

## Preparar cada Mac

Instala manualmente la CLI desde la [release oficial](https://github.com/joseangelsosa/visor-pruebas-directo/releases/tag/v0.1.0) y configura Tailscale Serve privado según el [README oficial](https://github.com/joseangelsosa/visor-pruebas-directo#readme). Revisa las rutas existentes de Serve antes de configurarlo. La CLI requiere Node compatible con la entrega. Cada Mac necesita su propia instalación y configuración.

En el primer uso y en los siguientes, la skill consulta `visor-pruebas integrate doctor`. Comprueba contrato 1, conexión de Tailscale y Serve privado. Si falta un requisito, comunica el problema y remite al README oficial antes de abrir vídeo. El diagnóstico explícito también está disponible desde la terminal.

```sh
python3 -B tools/sdlc/visor_support.py doctor
```

La sincronización no instala la CLI, modifica Tailscale ni inicia sesiones. Las instrucciones de uso de la skill instalada rigen la apertura solicitada por la persona.

## Mantenimiento del framework

Tras revisar una entrega oficial, genera el paquete desde su tag y commit exactos con una cuenta autorizada al repositorio privado. Obtén el SHA-256 del archivo oficial y comprueba la procedencia antes de importarlo.

```sh
python3 -B tools/sdlc/import_visor.py --version VERSION --commit COMMIT --sha256 SHA256
```

El importador resuelve el tag, comprueba el commit y la huella y genera `visor_bundle.py`. Incluye el paquete generado en la entrega del framework después de revisar los cambios y ejecutar las comprobaciones. Una versión ya incluida no puede cambiar de procedencia.
