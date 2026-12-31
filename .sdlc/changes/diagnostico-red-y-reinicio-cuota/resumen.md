# Diagnóstico de red y reinicio de cuota

Alcance de corrección compatible en sync y aviso SDLC. La consulta Git restringida falló por resolución y una consulta autorizada de solo lectura funcionó. La herramienta de cuota devolvió un reinicio futuro y una zona local válida. No se modifica Video Studio ni se publica.

## Candidata para aceptación

Huella 655c1b683939f5ba541ef1c1fbdf3d173c429db2f39efe5736b62bd22aab9857. OpenSpec estricto válido. La suite completa pasó 144 pruebas sin omisiones y la puerta SDLC está lista. Se usó un ciclo para corregir la preparación de una prueba y comprobar las instrucciones de reintento.

La consulta Git de solo lectura funcionó con permisos de red en esta sesión. El reintento depende de los permisos que ofrezca cada entorno y puede requerir autorización. La prueba automática del reintento verifica las instrucciones de la skill. El formateador verifica marcas futuras, pasadas, zonas y cambio de día sin guardar datos de cuenta.

Escenarios para aceptación

- Ante un fallo DNS, conservar la instalación y distinguir una posible restricción de red.
- Reintentar una consulta de lectura cuando el entorno permita el acceso.
- Informar de acceso denegado sin divulgar credenciales.
- Mostrar la hora local de reinicio de 5 h cuando sea válida y omitirla si no lo es.

Pendiente de aceptación humana. Sin commit, push ni publicación. Los consumidores recibirán la corrección después de publicar una entrega y sincronizar.

## Cierre

La persona aceptó la candidata 655c1b683939f5ba541ef1c1fbdf3d173c429db2f39efe5736b62bd22aab9857 con «guarda commit y push para probar». La puerta de aceptación pasó y OpenSpec archivó el cambio en openspec/changes/archive/2026-12-31-diagnostico-red-y-reinicio-cuota. Se autorizan commit y push.
