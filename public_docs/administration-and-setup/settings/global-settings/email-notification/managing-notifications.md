# Gestión de Notificaciones

Abra **Ajustes → Comunicación y notificaciones → Notificación de correo electrónico** para ver las reglas de su organización. Una regla conecta un estado de documento con una plantilla de correo electrónico y un destinatario. El ejemplo siguiente muestra una regla para facturas.

## Ejemplo: una factura está lista para validación

Antes de crear una regla, prepare una plantilla de correo electrónico para **Invoice** en **Ajustes → Comunicación y notificaciones → Plantillas de correo electrónico**. La plantilla aporta el asunto y el mensaje del correo electrónico.

1. Seleccione **Nuevo** en la página **Notificación De Correo Electrónico**.
2. Escriba un nombre como **Invoice ready for validation**, seleccione **Invoice** como tipo de documento y elija la plantilla de correo electrónico preparada.
3. Elija **Ready for validation** como estado y **Medio** como prioridad. Configure **Unidad de tiempo** en **MINUTOS** y **Demora** en **10**. La demora mínima en minutos es de cinco.
4. Seleccione **Enviar correo electrónico al usuario/grupo asignado**. Active **No repetir** si el mensaje debe enviarse solo una vez. Revise el destinatario y el momento de envío y seleccione **Guardar**.

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-edit-es-20261011.png" alt="Regla de notificación rellenada para Invoice, con demora de diez minutos y envío al usuario o grupo asignado"><figcaption><p>La regla de ejemplo abierta para editar. Sus valores muestran cuándo y a quién se envía la notificación.</p></figcaption></figure>

La regla aparece ahora en la lista. Compruebe el nombre, el tipo de documento, el estado, la demora y el destinatario antes de activar una regla. Una regla que no está activa muestra **Activar** en su menú **Actions**.

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-list-es-20261011.png" alt="Lista de Notificación de correo electrónico con la regla de ejemplo para Invoice"><figcaption><p>La regla aparece en la lista.</p></figcaption></figure>

## Editar, activar o eliminar una regla

Abra el menú **Actions** de la fila. **Editar** abre la regla con sus valores actuales. **Activar** habilita una regla inactiva; una regla activa ofrece **Desactivar** en su lugar. **Registros** abre el historial de notificaciones de la regla: para cada notificación muestra el nombre del documento, la hora a la que se desencadenó, el destinatario y el estado, de modo que pueda comprobar si se envió un correo electrónico para un documento y cuándo. **Borrar** elimina la regla tras la confirmación en el aviso **¿Está seguro?**. Compruebe los destinatarios y el momento de envío antes de activar o cambiar una regla: una demora corta combinada con **Repetir** puede provocar muchos correos electrónicos para el mismo documento.

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-actions-es-20261011.png" alt="Menú Actions de una regla de notificación inactiva con Editar, Desactivar, Registros y Borrar"><figcaption><p>Las acciones disponibles dependen de si la regla está activa.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-delete-es-20261011.png" alt="Aviso de confirmación ¿Está seguro? antes de borrar la regla de notificación"><figcaption><p>El borrado pide confirmación y no se puede deshacer después.</p></figcaption></figure>

En **Registros** verá por cada envío el **Nombre Del Documento**, la fecha en **Desencadenado En**, el **Destinatario** y el **Estado** de la notificación.

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-logs-es-20261011.png" alt="Diálogo Registros con los envíos de la regla: nombre del documento, fecha de disparo, destinatario y estado"><figcaption><p>Los registros le muestran si cada notificación se envió correctamente.</p></figcaption></figure>

Si la lista muestra **No Record Found!**, cree primero una regla. Si la lista de **Tipo de Documento** o de plantillas de correo electrónico está vacía, configure un tipo de documento activo y una plantilla que corresponda antes de volver a este formulario.

Para la configuración inicial, consulte [Configuración de Notificaciones](configuracion-de-notificaciones.md). Si los correos electrónicos no llegan como espera, consulte [Solución de problemas](solucion-de-problemas.md).
