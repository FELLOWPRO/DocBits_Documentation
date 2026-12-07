# Configurar notificaciones por correo

Las notificaciones por correo electrónico pueden avisar a los destinatarios cuando un documento alcanza un estado seleccionado. Antes de crear una notificación, asegúrese de que existe una [plantilla de correo electrónico](../e-mail-templates.md) para el tipo de documento que desea usar.

## Abrir la lista de notificaciones

En **Ajustes**, elija **Comunicación y notificaciones → Notificación de correo electrónico**. La lista muestra las reglas existentes con su tipo de documento, estado, prioridad, demora, destinatario y último cambio. Seleccione **Nuevo** para crear una regla.

<figure><img src="../../../../.gitbook/assets/dbdc640-notifications-list-es-20261011.png" alt="Lista de Notificación de correo electrónico con la regla de ejemplo"><figcaption><p>Seleccione Nuevo para configurar una notificación por correo electrónico.</p></figcaption></figure>

## Configurar una regla

El diálogo **Nuevo** contiene los siguientes controles:

| Control | Qué introducir |
| --- | --- |
| **Nombre** | Un nombre que reconozca en la lista de notificaciones. Use letras, números y espacios. |
| **Tipo de documento** | El tipo de documento al que se aplica esta regla. Elíjalo antes de seleccionar una plantilla. |
| **Seleccionar plantilla de correo electrónico** | Una plantilla del tipo de documento elegido. El selector no está disponible hasta que se cargan las plantillas correspondientes. |
| **Estado** | El estado del documento que activa la notificación. |
| **Prioridad** | **Bajo**, **Medio** o **Alto**. El valor se guarda con la regla y se muestra en la columna **Prioridad** de la lista de notificaciones, para que pueda distinguir las reglas urgentes de las rutinarias. |
| **Unidad de tiempo** y **Demora** | Cuánto esperar antes de enviar. La unidad de tiempo es minutos, horas o días. El correo electrónico se envía solo si el estado del documento sigue sin cambiar tras la demora. En minutos, la demora debe ser de al menos cinco; introduzca un número entero. |
| **No repetir / Repetir** | Active **Repetir** si la notificación debe enviarse de nuevo mientras la condición siga cumpliéndose, por ejemplo como recordatorio de un documento que permanece en el estado. |
| **Enviar correo electrónico al usuario/grupo asignado** | Envía al destinatario asignado del documento en lugar de a una dirección fija. Esto oculta **Dirección de correo electrónico**. |
| **Dirección de correo electrónico** | Introduzca una dirección válida cuando la opción de destinatario asignado esté desactivada. |
| **Reenviar notificación al reasignar** | Envía de nuevo si el documento se asigna a otra persona, de modo que el nuevo responsable también quede informado. |

<figure><img src="../../../../.gitbook/assets/s150-image-41-1-es.png" alt="Diálogo de configuración de una notificación por correo."><figcaption><p>Elija un tipo de documento y su plantilla de correo electrónico y defina después el desencadenante y el destinatario.</p></figcaption></figure>

Cuando se selecciona **Enviar correo electrónico al usuario/grupo asignado**, el campo fijo **Dirección de correo electrónico** desaparece. El interruptor de repetición cambia su etiqueta de **No repetir** a **Repetir**.

Seleccione **Guardar** para añadir la regla a la lista, o **Cancelar** para descartar el borrador. Si **Seleccionar plantilla de correo electrónico** no ofrece opciones, cree primero una plantilla para el tipo de documento seleccionado y vuelva después a este diálogo.

## Consejos para buenas reglas de notificación

* **Elija los desencadenantes con cuidado.** Cree reglas solo para estados en los que alguien tenga que actuar, para no inundar a los destinatarios de correos electrónicos.
* **Use la demora y la repetición con moderación.** Una demora corta junto con **Repetir** puede enviar muchos correos electrónicos para el mismo documento. Empiece con una demora más larga y acórtela si hace falta.
* **Prefiera el usuario o grupo asignado** a una dirección de correo fija, para que los cambios de responsabilidad no requieran modificar la regla.
* **Mantenga actualizadas las direcciones fijas** cuando use **Dirección de correo electrónico**, por ejemplo tras cambios de personal.
* **Pruebe cada regla nueva** con un documento de prueba en el estado seleccionado y compruebe el resultado en los [registros de la regla](managing-notifications.md).

{% embed url="https://youtu.be/R5IrCpiP__4" %}
{% endembed %}
