# Siguiente paso y rechazar un documento

> En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar.

Después de leer el [informe de validación](validation-report.md), el informe le indica qué hacer. También puede rechazar el documento.

## Qué hacer después

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-es.png" alt="Evaluación, siguiente paso y acciones del informe."><figcaption><p>Evaluación, siguiente paso y acciones del informe.</p></figcaption></figure>

La **Assessment** dice en una frase si la factura es conforme. El bloque **Next step** le indica qué hacer:

| Resultado | Siguiente paso |
| --- | --- |
| Al menos un **error** | Solicite al remitente una factura corregida o rechace el documento. Una factura corregida es un documento nuevo. |
| Solo **advertencias** | Puede continuar con el documento. |

Los botones al final del informe:

* **Reject document**: abre el cuadro de diálogo de rechazo (véase más abajo).
* **Report (HTML)** e **Report (XML)**: descargan el informe, por ejemplo para enviarlo al proveedor.
* **Close** (o **Back to document**): cierra el informe y vuelve al documento.

## Rechazar un documento

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-es.png" alt="Diálogo para rechazar la factura ficticia. Se canceló el rechazo."><figcaption><p>Diálogo para rechazar la factura ficticia. Se canceló el rechazo.</p></figcaption></figure>

1. En el informe, seleccione **Reject document**.
2. Revise el **Reason**. DocBits lo rellena a partir de los errores del informe. Puede editar el texto.
3. Seleccione **Reject document** para confirmar. El estado cambia a **Rejected**. El motivo se guarda como nota y el informe permanece asociado al documento.

Seleccione **Cancel** para dejar el documento como está.

> Solo los usuarios con permiso para editar documentos ven **Reject document**. El botón se oculta cuando el documento ya está rechazado o completado.

## Rechazar desde la pantalla de error

La [pantalla de error](validation-error-screen.md) ofrece la misma acción como **Reject** en su cuadro **Next step**. El diálogo indica el archivo, el vendedor y el número de factura, y le avisa de que el documento recibe el estado **Rejected** con una nota en su historial y de que no se informa al proveedor. Pide un motivo y se confirma con **Reject now**. Si algo falla, el mensaje aparece dentro del diálogo y puede intentarlo de nuevo. El cuadro ofrece también **Download invoice XML** (el archivo tal como se recibió, por ejemplo para devolverlo al proveedor) y **Print report**.
