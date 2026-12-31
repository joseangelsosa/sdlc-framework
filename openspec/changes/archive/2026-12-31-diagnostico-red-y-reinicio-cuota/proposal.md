## Why
La comprobación de versiones informa de un origen que no responde cuando la sesión puede estar restringida por la red. El aviso de cuota puede omitir una hora de reinicio disponible.

## What Changes
- Clasificar los fallos de Git sin revelar stderr ni credenciales y guiar un reintento de lectura con los permisos de red del entorno.
- Formatear de forma comprobable el reinicio de 5 h en la zona local y mostrarlo si es válido.
- Conservar la instalación cuando no se pueda consultar el origen.

## Impact
framework-sync y continuity. SemVer propuesto patch por corrección compatible del diagnóstico y aviso. Sin publicación ni cambios en consumidores.
