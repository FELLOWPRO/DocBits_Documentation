# Modificar los detalles del usuario

Utilice esta página para cambiar los datos o los derechos de un usuario, desactivar una cuenta cuando alguien se va o eliminar un usuario de forma definitiva. Necesita derechos de administrador. Abra **Ajustes → Organización y acceso → Usuarios**.

<figure><img src="../../../../../.gitbook/assets/prior-u001-es.png" alt="Lista de usuarios en Ajustes con las columnas Nombre, Correo electrónico, Última conexión, Admin, System Admin y Activo"><figcaption><p>Ajustes → Organización y acceso → Usuarios. Haga clic en una fila para abrir el usuario o use el menú Acciones de la fila.</p></figcaption></figure>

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
   | **Admin** | Concede derechos de administrador: acceso a todos los ajustes y a la gestión de usuarios. Al marcar **System Admin** se establece automáticamente. |
   | **System Admin** | La única cuenta que DocBits utiliza para acciones automáticas. Si la organización ya tiene una, DocBits rechaza una segunda. No puede cambiarlo para su propia cuenta. Consulte [Privilegios de administrador](admin-privileges.md#administrador-y-administrador-del-sistema). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-es.png" alt="Diálogo Editar usuario con nombre, correo electrónico, contraseña, Cuenta activa y campos de rol"><figcaption><p>El diálogo Editar usuario.</p></figcaption></figure>

4. Haga clic en **Guardar**.

Un cambio de rol afecta a lo que el usuario puede hacer en Ajustes. Si concede o retira derechos de **Admin**, compruebe después que el usuario puede seguir haciendo su trabajo. Qué documentos ve el usuario se controla por separado con [Grupos y permisos](../groups-and-permissions/README.md).

## La página de detalle del usuario

Haga clic en una fila para abrir la página de detalle. Muestra el nombre, una insignia **Activo** o **Inactivo**, la dirección de correo electrónico y el último inicio de sesión, y ofrece los botones **Reenviar correo electrónico para establecer la contraseña**, **Editar** y **Eliminar usuario**. Debajo, unas tarjetas muestran la información de la cuenta (fecha de creación, empresa, rol, si el usuario es Admin o System Admin), los grupos y suborganizaciones a los que pertenece el usuario y la actividad reciente (último inicio de sesión, quién editó la cuenta por última vez, historial de inicios de sesión).

**Reenviar correo electrónico para establecer la contraseña** envía un nuevo enlace tras una confirmación. El enlace es válido durante 24 horas; un enlace anterior sigue siendo válido. DocBits permite un correo por usuario y minuto y no lo envía para cuentas desactivadas.

## Desactivar un usuario en lugar de eliminarlo

Cuando alguien deja la empresa o está ausente durante un tiempo prolongado, desactive **Cuenta activa**. El usuario ya no puede iniciar sesión y la cuenta permanece en la lista (se muestra con la casilla **Activo** desmarcada), de modo que puede volver a activarla más adelante. Las pertenencias a suborganizaciones se conservan. Prefiera esta opción a eliminar.

## Eliminar un usuario

La eliminación es permanente y quita al usuario de su organización y de todas sus suborganizaciones. No puede eliminar su propia cuenta. DocBits le avisa: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Antes de eliminar, compruebe qué tareas o documentos están asignados al usuario y transfiéralos a un compañero, para que no quede nada sin terminar.
2. Elija **Eliminar** en el menú de fila del usuario (o **Eliminar usuario** en la página de detalle).
3. Confirme con **Eliminar usuario**.
