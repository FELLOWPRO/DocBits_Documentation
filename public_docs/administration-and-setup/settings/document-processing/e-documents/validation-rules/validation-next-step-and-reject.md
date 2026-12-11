# Siguiente paso y rechazar un documento

El rechazo manual guarda el motivo sin enviar un correo. Antes de escribir al proveedor, compruebe si la validación automática ya generó un aviso. [Enrutamiento de notificaciones](../notification-routing.md)

## Qué hacer después

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-es.png" alt="La evaluación, el siguiente paso y los botones al final del informe"><figcaption><p>La evaluación, el siguiente paso y los botones al final del informe</p></figcaption></figure>

La **Assessment** dice en una frase si la factura es conforme. El bloque **Next step** le indica qué hacer:

| Resultado | Siguiente paso |
| --- | --- |
| Al menos un **error** | Si cambia un ajuste, reinicie el procesamiento. Si el proveedor corrige la factura, tramite el nuevo archivo como un documento aparte. |
| Solo **advertencias** | Si DocBits no pudo terminar la comprobación, consulte el código antes de pedir una corrección. Un aviso puede indicar que faltan reglas. [Códigos del informe de validación](validation-findings.md) |

Los botones al final del informe:

* **Reject document**: abre el cuadro de diálogo de rechazo (véase más abajo).
* **Report (HTML)** e **Report (XML)**: descargan el informe, por ejemplo para enviarlo al proveedor.
* **Close** (o **Back to document**): cierra el informe y vuelve al documento.

## Rechazar un documento

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-es.png" alt="El motivo se rellena a partir de los errores del informe. Puede editarlo."><figcaption><p>El motivo se rellena a partir de los errores del informe. Puede editarlo.</p></figcaption></figure>

1. En el informe, seleccione **Reject document**.
2. Revise el **Reason**. DocBits lo rellena a partir de los errores del informe. Puede editar el texto.
3. Seleccione **Reject document** para confirmar. El estado cambia a **Rejected**. El motivo se guarda como nota y el informe permanece asociado al documento.

Seleccione **Cancel** para dejar el documento como está.

> Solo los usuarios con permiso para editar documentos ven **Reject document**. El botón se oculta cuando el documento ya está rechazado o completado.

## Rechazar desde la pantalla de error

La [pantalla de error](validation-error-screen.md) ofrece la misma acción como **Reject** en su cuadro **Next step**. El diálogo indica el archivo, el vendedor y el número de factura, y le avisa de que el documento recibe el estado **Rejected** con una nota en su historial y de que no se informa al proveedor. Pide un motivo y se confirma con **Reject now**. Si algo falla, el mensaje aparece dentro del diálogo y puede intentarlo de nuevo. El cuadro ofrece también **Download invoice XML** (el archivo tal como se recibió, por ejemplo para devolverlo al proveedor) y **Print report**.
