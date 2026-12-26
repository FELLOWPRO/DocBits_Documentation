# Ajustes generales de proveedores

<figure><img src="../../../.gitbook/assets/prior-t012-es.png" alt="Página de configuración general del proveedor con las secciones de configuración del portal de proveedores"><figcaption><p>Página de configuración general del proveedor. De arriba abajo: General (campos de invitación adicionales, Status, Vendor ID Grouping), Subir logotipo, Política y declaración de privacidad y Documentos de referencia para el registro de proveedores.</p></figcaption></figure>

### Descripción general

La página **Supplier General Settings** configura el aspecto y el comportamiento del portal de proveedores para sus proveedores. Ábrala desde **Settings → Supplier Settings → Supplier General Settings**. Está disponible para los administradores. Contiene seis secciones:

* **General** — tres módulos que dan forma al flujo de incorporación de proveedores:
  * **Supplier Portal Additional Invitation Fields**: añada campos adicionales al formulario de registro del proveedor.
  * **Status**: defina los estados del flujo por los que puede pasar un proveedor y quién puede aprobar cada uno.
  * **Vendor ID Grouping**: agrupe varios ID de proveedor para que se traten como un solo proveedor.
* **Upload Logo** — el logotipo de la empresa que se muestra en el portal de proveedores y en los correos de invitación.
* **Policy and Privacy Statement** — su política y declaración de privacidad para el portal de proveedores, mostrada como PDF.
* **Supplier Registration Reference Documents** — documentos de referencia que los proveedores pueden consultar durante el registro.

Las secciones solo tienen sentido una vez habilitado el módulo **Supplier Portal**; consulte [Portal de proveedores](../../setup/supplier-portal/README.md) para saber cómo activarlo.

### Supplier Portal Additional Invitation Fields

Por defecto, los proveedores se registran con los campos estándar del diseño de proveedores. Esta sección le permite solicitar además campos de los datos maestros de proveedores (por ejemplo **VAT ID**, **Website**, **IBAN** o **Contact Person**) durante el registro.

1. Active el interruptor **Supplier Portal Additional Invitation Fields**.
2. En la lista desplegable **Fields** que aparece, seleccione uno o varios campos. La lista contiene los campos definidos para el tipo de datos maestros de proveedores; si está vacía, los campos de los datos maestros de proveedores todavía no se han configurado en su organización.
3. La selección se guarda automáticamente. Los proveedores invitados ven ahora los campos seleccionados en el formulario de registro.

### Status

La sección **Status** define el flujo por el que pasa un registro de proveedor. El panel izquierdo enumera todos los estados en orden; el panel derecho configura el estado que seleccione. Para saber en qué se diferencian los estados de activación, invitación, registro y aprobación, consulte [Portal de proveedores — Entender el acceso y el estado](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Reorder statuses**: arrastre un estado por el asa de su izquierda. El nuevo orden se guarda automáticamente.
* **Select a status**: haga clic en un estado de la lista para cargarlo en el panel **Configure Status**. Los estados integrados están bloqueados: no se pueden cambiar su nombre ni sus ajustes de aprobación y no se pueden eliminar.
* **Status Name**: escriba un nombre para crear un estado personalizado nuevo (cuando no hay ninguno seleccionado) o renombrar el estado personalizado seleccionado.
* **Approval Status**: active **Mark this as a status that requires approval** si un proveedor solo puede salir de este estado tras una aprobación explícita. El estado lleva entonces una insignia *Approval* en la lista.
* **Who Can Approve**: cuando un estado requiere aprobación, elija qué roles pueden aprobarlo: **Admin User**, el **Referrer** (el usuario que invitó al proveedor), el **Assignee** y cualquier número de **User Groups**.
* **Save Changes** guarda el estado seleccionado; **Reset** vacía el formulario.
* **Delete a custom status**: haga clic en el icono de papelera junto a él y confirme. Los estados integrados no se pueden eliminar.

### Vendor ID Grouping

Use **Vendor ID Grouping** cuando el mismo proveedor aparece en su sistema con varios ID de proveedor (por ejemplo tras una fusión o entre plantas). Todos los ID de un grupo se tratan como un único proveedor en el portal de proveedores.

1. En el campo de entrada, introduzca los ID de proveedor separados por comas (por ejemplo `1001, 1002`).
2. Haga clic en **Create new group**. Cada grupo necesita al menos dos ID; de lo contrario se muestra un aviso y no se crea ningún grupo.
3. Cada grupo aparece como una fila de chips de ID con las etiquetas **GROUP 1**, **GROUP 2**, etc. Los cambios se guardan automáticamente.
4. **Edit a group**: haga clic en su fila, ajuste la lista separada por comas y haga clic en **Save** (o **Cancel** para descartar).
5. **Delete a group**: haga clic en el icono de papelera al final de la fila.

### Subir logotipo

El logotipo identifica a su empresa en el portal de proveedores y en los correos electrónicos de invitación, de modo que los proveedores reconozcan que el portal es suyo.

1. En la sección **Upload Logo**, seleccione el campo de archivo y elija un archivo de imagen de su ordenador.
2. Junto al campo se muestra una vista previa de la imagen.
3. Seleccione **Save** para aplicar el logotipo. Si selecciona **Save** sin elegir una imagen, DocBits le pide que suba primero una imagen.

Use una imagen con fondo transparente o blanco que sea legible en tamaño pequeño y compruebe el resultado en el portal de proveedores tras guardar. La página no indica un tamaño de imagen ni un tamaño de archivo requeridos; si un logotipo se rechaza o se ve mal, pruebe con un archivo más pequeño en un formato de imagen habitual como PNG o JPEG.

### Política y declaración de privacidad

Esta sección muestra la política y declaración de privacidad que pertenece a su portal de proveedores, para que los proveedores vean cómo se tratan sus datos. El documento se muestra como vista previa en PDF. Si todavía no se ha subido ninguna declaración, la sección lo indica.

1. En la sección **Policy and Privacy Statement**, suba el documento.
2. Compruebe la vista previa que se muestra.

Haga que su departamento jurídico revise el documento antes de subirlo y manténgalo actualizado cuando cambien sus políticas.

### Documentos de referencia para el registro de proveedores

Esta sección contiene documentos que ayudan a los proveedores durante el registro, por ejemplo un formulario de alta de IVA o una plantilla de licencia comercial. Los documentos subidos se enumeran en una tabla con las columnas **Name** y **File Type**.

* **Upload**: haga clic en **Upload** y elija el archivo. Aparece en la tabla cuando termina la subida.
* **Preview**: haga clic en el icono de ojo junto al nombre de un documento para abrirlo en una ventana de vista previa.
* **Copy link**: use la acción de copiar de la columna **Actions** para copiar al portapapeles un enlace al documento, por ejemplo para añadirlo a sus propias instrucciones.
* **Delete**: use la acción de eliminar de la columna **Actions** y confirme el aviso.
