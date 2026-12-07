# Solución de problemas habituales

| Síntoma | Causa probable y qué hacer |
| --- | --- |
| **Configurar** no guarda el proveedor de identidad. | No se seleccionó ningún archivo de metadatos. Seleccione primero el XML del proveedor de identidad con **Importar**; un ID de inquilino por sí solo no basta. |
| La configuración se acepta pero el inicio de sesión falla. | Puede que haya cargado los metadatos del proveedor de servicios de DocBits en lugar de los del proveedor de identidad. Exporte el XML de su proveedor de identidad e importe ese archivo. |
| El proveedor de identidad rechaza la solicitud. | Compare el ID de entidad, la URL SSO (URL del assertion consumer) y la URL SLO del proveedor de identidad con los valores de **Configuración del proveedor de servicios SSO**. Cada dirección debe estar completa, con esquema, host y ruta. |
| El inicio de sesión funciona, pero el usuario acaba en la organización equivocada o tiene un acceso incorrecto. | Compruebe que el correo electrónico del usuario en el proveedor de identidad coincide con el usuario de DocBits y compruebe la asignación del usuario en el proveedor de identidad. |
| El SSO funcionaba y dejó de funcionar. | Puede que el certificado o los metadatos del proveedor de identidad hayan caducado o se hayan renovado. Exporte los metadatos actuales e impórtelos de nuevo. |
| El cierre de sesión no finaliza la sesión en otras aplicaciones. | El cierre de sesión único (Single Log-Out) solo funciona cuando el proveedor de identidad y DocBits lo admiten y lo han configurado. |

Si no encuentra la causa, mantenga su sesión de administrador, anote la hora del inicio de sesión fallido y el usuario, y póngase en contacto con el soporte de DocBits o con el administrador de su proveedor de identidad.

Consulte [Configurar el inicio de sesión único (SSO)](configuring-single-sign-on-sso/README.md) para las guías de configuración.
