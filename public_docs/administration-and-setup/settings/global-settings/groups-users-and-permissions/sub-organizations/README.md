# Suborganizaciones

Las suborganizaciones le permiten dividir una organización de DocBits en partes, por ejemplo por departamento, ubicación o unidad de negocio, para mantener separados usuarios y documentos. Úselas en configuraciones con varias entidades en las que cada unidad solo debe trabajar con sus propios documentos. Ábralas en **Ajustes → Organización y acceso → Suborganizaciones**. La página solo está disponible para administradores.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/es.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Lista de suborganizaciones con las columnas Nombre, Descripción y Acciones y el botón Nuevo"><figcaption><p>Ajustes → Organización y acceso → Suborganizaciones.</p></figcaption></figure>

## ¿Suborganizaciones o grupos?

| Utilice… | Cuando quiera… |
|---|---|
| **Suborganizaciones** | Separar personas y documentos por unidad de la empresa. Un usuario trabaja en una suborganización a la vez y ve los documentos de esa unidad. |
| **[Grupos y permisos](../groups-and-permissions/README.md)** | Controlar qué pueden hacer los usuarios (ver, editar, aprobar, eliminar) y a qué documentos pueden acceder dentro de la organización. |

Ambos se pueden combinar. No cree una suborganización solo para restringir lo que puede hacer un rol; para eso use un grupo.

## Principales ventajas

* **Organización estructurada**: agrupe usuarios y documentos por departamento, ubicación o unidad de negocio.
* **Asignación clara**: un usuario ve los documentos de la suborganización a la que está asignado. Las suborganizaciones no llevan derechos propios; lo que puede hacer un usuario se establece con [Grupos y permisos](../groups-and-permissions/README.md).

## Lista de suborganizaciones

| Columna | Descripción |
|--------|-------------|
| **Nombre** | El nombre de la suborganización. |
| **Descripción** | Una breve descripción del propósito de la suborganización; se muestra como «-» si está vacía. |
| **Acciones** | Menú de fila con **Administrar usuarios**, **Editar** y **Borrar**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-es.png" alt="Lista de suborganizaciones con el menú Acciones de una fila abierto, con Administrar usuarios, Editar y Borrar"><figcaption><p>El menú **Acciones** de la fila con **Administrar usuarios**, **Editar** y **Borrar**. Algunos nombres y descripciones son marcadores de posición.</p></figcaption></figure>

Utilice la barra **Buscar suborganización** para encontrar suborganizaciones por su nombre; la lista se filtra mientras escribe. Las columnas se pueden ordenar y reordenar arrastrando; DocBits recuerda su orden.

## Crear una suborganización

1. Haga clic en el botón **+ Nuevo** en la esquina superior derecha.
2. Introduzca el **Nombre del campo** (el nombre de la suborganización, obligatorio) y una **Descripción** opcional.
3. Haga clic en **Guardar**.

Reglas para el nombre:

* DocBits guarda el nombre en **mayúsculas**, escriba lo que escriba («north» se convierte en NORTH).
* El formulario acepta letras, dígitos, guiones bajos y espacios; otros caracteres, como un guion, se rechazan.
* El nombre debe ser único dentro de su organización; de lo contrario, DocBits informa de que ya existe otra suborganización con ese nombre.
* El nombre puede tener hasta 80 caracteres y la descripción hasta 255.

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-es.png" alt="Diálogo Crear nueva suborganización con un guion en el nombre y el mensaje de validación El campo solo puede contener caracteres"><figcaption><p>Un nombre con un carácter no permitido, aquí un guion, se rechaza con un mensaje bajo el campo.</p></figcaption></figure>

Crear una suborganización solo añade el nombre y la descripción; no copia ajustes ni documentos de otra unidad.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-es.png" alt="Diálogo para crear una suborganización con los campos Nombre y Descripción"><figcaption><p>El diálogo para crear una suborganización.</p></figcaption></figure>

## Gestionar los usuarios de una suborganización

Elija **Administrar usuarios** en el menú **Acciones** de la fila para ver los usuarios de la suborganización. El diálogo tiene un campo de búsqueda para el nombre del usuario y un botón **Agregar usuario**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization.png" alt="Lista de los usuarios de una suborganización"><figcaption><p>Los usuarios de una suborganización.</p></figcaption></figure>

Para añadir un usuario, selecciónelo en el diálogo **Agregar usuario**. La opción **Eliminar de otras suborganizaciones** decide si el usuario se saca al mismo tiempo de sus otras suborganizaciones; déjela desactivada si el usuario debe trabajar en varias unidades.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-es.png" alt="Diálogo Agregar usuario sobre la lista de usuarios de una suborganización, con el campo Seleccionar usuario y la casilla Eliminar de otras suborganizaciones"><figcaption><p>Añadir un usuario a una suborganización. Los nombres de la lista de fondo son marcadores de posición.</p></figcaption></figure>

Para sacar a un usuario de la suborganización, abra el menú de fila del usuario en el diálogo y elija **Eliminar**. Esto solo quita la asignación; la cuenta de usuario permanece. Las propias cuentas de usuario (nombre, derechos, estado activo) se editan en la página [Usuarios](../users/README.md).

## Editar o eliminar una suborganización

* **Editar** en el menú **Acciones** de la fila cambia el **Nombre** y la **Descripción**.
* **Borrar** pide confirmación antes de quitar la suborganización. La suborganización se marca como eliminada y desaparece de la lista, pero no se mueve ni se elimina nada con ella: las asignaciones de usuarios, los documentos y la configuración no se migran. Un usuario que trabaja actualmente en la suborganización eliminada vuelve a la organización principal. No puede deshacer la eliminación en esta página, así que compruebe qué usuarios y documentos pertenecen a la unidad antes de eliminarla.

## Opción «Mostrar organización cruzada» (Cross)

Este ajuste es un interruptor en la parte superior de la página Suborganizaciones. Se aplica a toda la organización y se guarda de inmediato. Cuando está activado, se puede seleccionar **CROSS** en el selector de organización (que se muestra cuando existen suborganizaciones), y el panel muestra entonces los documentos de todas las suborganizaciones en una única vista combinada en lugar de solo una.

### Cómo usar Cross

1. Vaya al **panel de control (Dashboard)**.
2. En la esquina superior derecha, donde se cambia entre suborganizaciones, seleccione **CROSS**.
3. La página se recarga y muestra los documentos de todas las suborganizaciones.
4. Para volver a la vista de una sola suborganización, seleccione una suborganización en el selector.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Selector de suborganizaciones cruzadas"><figcaption><p>Seleccionar Cross en el selector de organización de la esquina superior derecha</p></figcaption></figure>

Esto resulta útil para los administradores que necesitan una visión centralizada de todos los documentos de la organización.
