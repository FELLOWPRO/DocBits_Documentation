# Grupos, usuarios y permisos

Estas tres áreas responden a tres preguntas distintas: **quién** puede iniciar sesión (Usuarios), **en qué unidad de la empresa** trabaja (Suborganizaciones) y **qué** puede hacer y ver (Grupos y Permisos). Las tres se encuentran en **Ajustes → Organización y acceso**.

| Si necesita… | Abra… |
| --- | --- |
| Añadir o editar la cuenta de una persona, conceder o retirar derechos de administrador | **Ajustes → Organización y acceso → Usuarios**; lea [Usuarios](users/README.md). |
| Separar personas y documentos por unidad de la empresa | **Ajustes → Organización y acceso → Suborganizaciones**; lea [Suborganizaciones](sub-organizations/README.md). |
| Controlar qué puede ver y hacer un equipo, por tipo de documento y campo | **Ajustes → Organización y acceso → Grupos y Permisos**; lea [Grupos y permisos](groups-and-permissions/README.md). |

## Vídeo: crear un grupo y probar el acceso a documentos

Con los permisos de grupo ya activados, el vídeo crea un grupo de revisión y añade un usuario de prueba sin permisos de administrador. El grupo puede listar, ver y editar facturas asignadas; la eliminación, los cambios masivos y las aprobaciones permanecen desactivados. Tras guardar y volver a abrir los ajustes, el usuario normal ve la factura asignada y no ve un documento de control no asignado.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/es.mp4" %}

[Ver con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/es.html)

## Si un usuario no puede ver un documento o una acción

Compruebe primero la cuenta y la organización del usuario. Después compruebe los permisos de grupo del usuario: consulte [Control de Acceso](groups-and-permissions/access-control.md) y [Solución de problemas](groups-and-permissions/troubleshooting.md). Utilice una cuenta de prueba sin privilegios de administrador para confirmar el acceso que tendrá realmente un usuario normal antes de modificar una organización en producción, porque los administradores nunca están restringidos por los permisos de grupo. Activar o desactivar todo el sistema de permisos se describe en [Activando Permisos](groups-and-permissions/activating-permissions.md).
