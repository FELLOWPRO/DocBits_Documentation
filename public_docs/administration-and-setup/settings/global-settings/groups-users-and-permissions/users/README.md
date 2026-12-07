# Usuarios

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/es.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-es.png" alt="Lista de usuarios en Ajustes con las columnas Nombre, Correo electrónico, Última conexión, Administración, Administrador del sistema, Activo y Acciones; los nombres y las direcciones de correo son marcadores de posición"><figcaption><p>Ajustes → Organización y acceso → Usuarios. Los nombres y las direcciones de correo son marcadores de posición.</p></figcaption></figure>

La página Usuarios es donde los administradores gestionan a las personas que trabajan en su organización de DocBits: añadir un usuario, conceder o retirar derechos de administrador y desactivar cuentas cuando alguien se va. Ábrala en **Ajustes → Organización y acceso → Usuarios**. Qué documentos puede ver cada persona no se decide aquí, sino con [Grupos y permisos](../groups-and-permissions/README.md).

## Lista de usuarios

La tabla de usuarios muestra las siguientes columnas:

| Columna | Descripción |
|--------|-------------|
| **Nombre** | El nombre completo del usuario. |
| **Correo electrónico** | La dirección de correo electrónico del usuario, que se utiliza como identificador de inicio de sesión. |
| **Última conexión** | Fecha y hora del inicio de sesión más reciente del usuario. La columna no se puede ordenar. |
| **Admin** | Casilla de los privilegios de administrador. Los Admin pueden acceder a todos los ajustes y gestionar a otros usuarios. Puede marcarla o desmarcarla directamente en la lista; el cambio se guarda **de inmediato**, sin pregunta de confirmación (un mensaje breve lo confirma). |
| **System Admin** | Casilla que indica el único System Admin de la organización: la cuenta que DocBits utiliza para acciones automáticas en segundo plano (como las importaciones y exportaciones automatizadas). Un System Admin siempre tiene también privilegios de Admin. Solo lectura en la lista. Consulte [Privilegios de administrador](admin-privileges.md#administrador-y-administrador-del-sistema) para conocer la diferencia entre Admin y System Admin. |
| **Activo** | Muestra si la cuenta de usuario está actualmente activa (solo lectura en la lista). Los usuarios inactivos no pueden iniciar sesión. Cámbielo con **Cuenta activa** en el diálogo de edición. |
| **Acciones** | Menú de fila con **Editar** y **Borrar**. Al hacer clic en una fila se abre la página de detalle del usuario, que también ofrece **Reenviar correo electrónico para establecer la contraseña**. Consulte [Modificar los detalles del usuario](modifying-user-details.md). |

Utilice la barra de **Buscar** en la parte superior para encontrar usuarios por nombre, apellido o dirección de correo electrónico (no por ID). La lista se actualiza tras una breve pausa al escribir, o de inmediato al pulsar Intro. Las demás columnas se pueden ordenar haciendo clic en el encabezado y reordenar arrastrando; DocBits recuerda el orden en su navegador. La lista no tiene paginación.

## Historial de inicios de sesión

La propia página Usuarios solo muestra la fecha del último inicio de sesión. Para ver el historial completo de inicios de sesión correctos y fallidos, abra **Ajustes → Sistema y administración → Actividad y auditoría** y elija la pestaña **Iniciar sesión**. Consulte [Inicios de sesión (Actividad y auditoría)](login-analytics.md).

## Agregar un nuevo usuario

1. Haga clic en el botón **Agregar usuario** en la esquina superior derecha.
2. Complete el diálogo:
   * **Nombre de pila** y **Apellido**: el nombre completo del usuario. El apellido es obligatorio.
   * **Correo electrónico**: se utiliza como identificador de inicio de sesión y para las notificaciones. Debe ser una dirección de correo válida y no se puede cambiar después. Si la dirección ya está en uso, DocBits muestra un error.
   * **Admin** y **System Admin**: marque **Admin** para conceder derechos de administrador. Deje ambas casillas sin marcar para un usuario estándar. Al marcar **System Admin** también se conceden derechos de Admin.
3. Haga clic en **Guardar** para crear la cuenta de usuario. El nuevo usuario recibe un correo electrónico con un enlace para establecer la primera contraseña en la página Establecer contraseña. Si el correo no llega, abra el usuario y use **Reenviar correo electrónico para establecer la contraseña**. Consulte [Obtener acceso e iniciar sesión](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#primera-contrasena-para-cuentas-creadas-por-el-administrador).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-es.png" alt="Diálogo Agregar usuario con los campos Nombre de pila, Apellido y Correo electrónico y las opciones Administración y Administrador del sistema"><figcaption><p>El diálogo Agregar usuario.</p></figcaption></figure>

No hay un campo para el nombre de usuario ni para la contraseña: el usuario inicia sesión con la dirección de correo electrónico y establece la contraseña mediante el enlace del correo.

> **Nota:** Cada organización puede tener un único System Admin, y al elegirlo se conceden automáticamente también los derechos de Admin. También puede establecerlo o quitarlo más adelante en el diálogo **Editar usuario**, pero no para su propia cuenta. Consulte [Privilegios de administrador](admin-privileges.md#administrador-y-administrador-del-sistema) para saber cuándo conviene usarlo.

## Próximos pasos

* Cambiar o eliminar un usuario: [Modificar los detalles del usuario](modifying-user-details.md).
* Decidir qué puede ver y hacer el usuario: [Grupos y permisos](../groups-and-permissions/README.md).
* Entender los roles: [Privilegios de administrador](admin-privileges.md).
