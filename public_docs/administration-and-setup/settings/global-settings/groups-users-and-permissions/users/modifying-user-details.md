# Modificar los detalles del usuario

Utilice esta página para cambiar los datos o los derechos de un usuario, desactivar una cuenta cuando alguien se va o eliminar un usuario de forma definitiva. Necesita derechos de administrador. Abra **Ajustes → Organización y acceso → Usuarios**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-es.png" alt="Lista de usuarios con el menú Acciones de una fila abierto, con Editar y Borrar"><figcaption><p>Ajustes → Organización y acceso → Usuarios. Haga clic en una fila para abrir el usuario o use el menú Acciones de la fila con Editar y Borrar.</p></figcaption></figure>

## Editar un usuario

1. Abra **Ajustes → Organización y acceso → Usuarios**.
2. Busque al usuario (si la lista es larga, use la barra **Buscar**, que busca en el nombre y en la dirección de correo electrónico) y elija **Editar** en el menú de fila, o haga clic en la fila y use **Editar** en la página de detalle.
3. Cambie los campos en el diálogo **Editar usuario**:

   | Campo | Qué hace |
   |---|---|
   | **Nombre**, **Apellido** | El nombre del usuario tal como se muestra en DocBits. El apellido es obligatorio. |
   | **Correo electrónico** | Solo lectura. La dirección de correo electrónico no se puede cambiar. |
   | **Contraseña** y **Confirmar contraseña** | Opcionales. Rellénelas solo si desea establecer una nueva contraseña para el usuario. La contraseña necesita al menos 8 caracteres con una letra minúscula, una mayúscula, un dígito y un carácter especial; el diálogo muestra qué reglas se cumplen y avisa si las dos entradas no coinciden. Una nueva contraseña establecida aquí cierra las sesiones actuales del usuario. |
   | **Cuenta activa** | Desactívela para impedir que el usuario inicie sesión sin eliminar la cuenta. |
   | **Solo se puede iniciar sesión a través de SSO** | Restringe al usuario a su proveedor de identidad y desactiva el inicio de sesión con contraseña. Consulte [Inicio de sesión solo mediante SSO](../../company-information/sso-only-sign-in.md). |
   | **Admin** | Concede derechos de administrador: acceso a todos los ajustes y a la gestión de usuarios. Al marcar **System Admin** se establece automáticamente. |
   | **System Admin** | La única cuenta que DocBits utiliza para acciones automáticas. Si la organización ya tiene una, DocBits rechaza una segunda. No puede cambiarlo para su propia cuenta. Consulte [Privilegios de administrador](admin-privileges.md#administrador-y-administrador-del-sistema). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-es.png" alt="Diálogo Editar usuario con nombre, correo electrónico, contraseña, Cuenta activa y campos de rol"><figcaption><p>El diálogo Editar usuario.</p></figcaption></figure>

4. Haga clic en **Guardar**.

Un cambio de rol afecta a lo que el usuario puede hacer en Ajustes. Si concede o retira derechos de **Admin**, compruebe después que el usuario puede seguir haciendo su trabajo. Qué documentos ve el usuario se controla por separado con [Grupos y permisos](../groups-and-permissions/README.md).

## La página de detalle del usuario

Haga clic en una fila para abrir la página de detalle. Muestra el nombre, una insignia **Activo** o **Inactivo**, la dirección de correo electrónico y el último inicio de sesión, y ofrece los botones **Reenviar correo electrónico para establecer la contraseña**, **Editar** y **Eliminar usuario**. Debajo, unas tarjetas muestran la información de la cuenta (fecha de creación, empresa, rol, si el usuario es Admin o System Admin), los grupos y suborganizaciones a los que pertenece el usuario y la actividad reciente (último inicio de sesión, quién editó la cuenta por última vez, historial de inicios de sesión).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-es.png" alt="Página de detalle del usuario con los botones Reenviar correo electrónico para establecer la contraseña, Editar y Eliminar usuario y las tarjetas Información de la cuenta, Acceso y membresía y Actividad reciente; el nombre y la dirección de correo son marcadores de posición"><figcaption><p>La página de detalle del usuario. El nombre y la dirección de correo son marcadores de posición.</p></figcaption></figure>

**Reenviar correo electrónico para establecer la contraseña** envía un nuevo enlace tras una confirmación. El enlace es válido durante 24 horas; un enlace anterior sigue siendo válido. DocBits permite un correo por usuario y minuto y no lo envía para cuentas desactivadas.

## Desactivar un usuario en lugar de eliminarlo

Cuando alguien deja la empresa o está ausente durante un tiempo prolongado, desactive **Cuenta activa**. El usuario ya no puede iniciar sesión y la cuenta permanece en la lista (se muestra con la casilla **Activo** desmarcada), de modo que puede volver a activarla más adelante. Las pertenencias a suborganizaciones se conservan. Prefiera esta opción a eliminar.

## Eliminar un usuario

La eliminación es permanente y quita al usuario de su organización y de todas sus suborganizaciones. No puede eliminar su propia cuenta. DocBits le avisa: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Antes de eliminar, compruebe qué tareas o documentos están asignados al usuario y transfiéralos a un compañero, para que no quede nada sin terminar.
2. Elija **Borrar** en el menú de fila del usuario (o **Eliminar usuario** en la página de detalle).
3. Confirme con **Delete User** (el diálogo de confirmación aparece en inglés en la interfaz).

<figure><img src="../../../../../.gitbook/assets/users-delete-dialog-20261207-es.png" alt="Diálogo de confirmación Delete User con la advertencia de que el usuario y todos los permisos asignados se eliminan de forma permanente, y los botones Cancelar y Delete User"><figcaption><p>El diálogo de confirmación. Use **Cancelar** si no está seguro.</p></figcaption></figure>
