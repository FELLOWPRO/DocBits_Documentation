# Solución de problemas

Si un correo electrónico esperado no llega, repase la siguiente tabla. Compruebe primero la regla, después el documento y por último el destinatario.

| Síntoma | Causa probable | Qué hacer |
| --- | --- | --- |
| No llega ningún correo electrónico | La regla no está activa. | En **Ajustes → Comunicación y notificaciones → Notificación de correo electrónico**, abra el menú **Acciones** de la regla y seleccione **Activar**. |
| No llega correo para un documento | El documento nunca alcanzó el estado de la regla, o su tipo difiere del tipo de la regla. | Compare el estado y el tipo del documento con la regla. |
| El correo llega más tarde de lo esperado | Aún no ha transcurrido la demora de la regla. La demora mínima es de cinco minutos. | Compruebe **Unidad de tiempo** y **Demora** de la regla. |
| No llega correo aunque la demora ha transcurrido | El estado del documento cambió antes de que terminara la demora. El correo solo se envía si el estado no ha cambiado tras la demora. | Abra los **Registros** de la regla para ver qué notificaciones se desencadenaron. |
| No se puede seleccionar la plantilla en la regla | No existe ninguna plantilla de correo electrónico para el tipo de documento. | Cree una plantilla para el tipo de documento en **Ajustes → Comunicación y notificaciones → Plantillas de correo electrónico** y vuelva a la regla. Consulte [Plantillas de correo electrónico](../e-mail-templates.md). |
| El destinatario no recibe el correo | **Enviar correo electrónico al usuario/grupo asignado** está activado, pero nadie está asignado al documento, o la dirección de correo fija es incorrecta. | Compruebe la asignación del documento o la **Dirección de correo electrónico** de la regla. Pida también al destinatario que revise la carpeta de spam. |
| Demasiados correos electrónicos | **Repetir** está activado con una demora corta. | Cambie a **No repetir** o alargue la demora. |

## Comprobar los registros

Abra el menú **Acciones** de la regla y seleccione **Registros**. El registro muestra el nombre del documento, la hora del desencadenante, el destinatario y el estado de cada notificación. Si el documento no aparece en el registro, la regla no se desencadenó para él. Si aparece, el correo electrónico se desencadenó y el siguiente paso es comprobar la dirección del destinatario y la carpeta de spam.
