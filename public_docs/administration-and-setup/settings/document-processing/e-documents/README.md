# Documentos electrónicos

DocBits valida las facturas electrónicas entrantes (e-invoices) según los estándares oficiales —**XRechnung**, **ZUGFeRD** y **Factur-X**— y enruta cualquier problema que detecte al responsable adecuado. Estos estándares describen los datos estructurados que contiene un archivo de factura, de modo que la factura pueda procesarse sin volver a introducir los datos manualmente. El grupo de ajustes **Documentos electrónicos** (**Ajustes → Procesamiento de documentos → Documentos electrónicos**) tiene estas páginas:

* **[Validación de facturas electrónicas](validation-rules/)**: elija qué versiones y perfiles de factura electrónica acepta y establezca la gravedad de cada regla de validación para su organización.
* **[Informe de validación](validation-rules/validation-report.md)**: lo que ve un usuario cuando una factura no supera la validación: los hallazgos en lenguaje claro, el siguiente paso y la opción de rechazar el documento.
* **[Validación para cada tipo de documento](validation-rules/validation-per-document-type.md)**: para administradores: active la validación y defina si bloquea, por tipo de documento, con un registro de cambios.
* **[Enrutamiento de notificaciones](notification-routing.md)**: aparece como **Acciones** en la barra lateral; decida qué hallazgos se pasan a qué responsable (un agente automatizado) para su seguimiento.
* **[Asignación de códigos fiscales](tax-code-mapping.md)**: asigne las categorías de IVA de la factura electrónica a los códigos fiscales de su ERP antes de la exportación.

Juntas le permiten decidir **qué se considera un problema** en una factura electrónica entrante y **quién se encarga de ello**.

## Activar o desactivar la validación de facturas electrónicas

Las páginas de Documentos electrónicos solo surten efecto una vez que la **validación de facturas electrónicas está activada para el tipo de documento**. El interruptor principal se encuentra en el propio tipo de documento.

Vaya a **Ajustes → Procesamiento de documentos → Tipos de documento**, seleccione el icono de engranaje (**More Settings**) en la tarjeta **Factura** y abra la tarjeta **Validación de facturas electrónicas**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-es.png" alt="Los interruptores de validación de facturas electrónicas en el tipo de documento Factura"><figcaption><p>Active o desactive la validación de facturas electrónicas por tipo de documento, con notificación opcional al proveedor</p></figcaption></figure>

* **Validar facturas electrónicas entrantes**: el interruptor principal. Cuando está **activado**, cada factura cargada se comprueba con las reglas oficiales de XRechnung (el conjunto de reglas KoSIT), los requisitos de formato PDF/A-3 del archivo de factura incrustado y las comprobaciones del IBAN y del NIF-IVA, usando las gravedades que haya definido en la página [Validación de facturas electrónicas](validation-rules/). Las facturas no válidas se bloquean. Cuando está **desactivado**, las facturas omiten por completo la validación de facturas electrónicas y las páginas Validación de facturas electrónicas y Enrutamiento de notificaciones no tienen efecto.
* **Notificar al proveedor en caso de rechazo**: aparece una vez activada la validación. Cuando está **activado**, una factura rechazada genera un correo al proveedor con los campos faltantes o incorrectos para que pueda volver a emitirla. Quién recibe y gestiona cada hallazgo se configura en la página [Enrutamiento de notificaciones](notification-routing.md).

> El interruptor descrito aquí está disponible para el tipo de documento **Factura**. La tabla [Validación para cada tipo de documento](validation-rules/validation-per-document-type.md) de la página de validación de facturas electrónicas muestra el estado de validación por tipo de documento y permite a los administradores decidir también si una comprobación fallida bloquea el documento.

También puede saltar directamente aquí con la **búsqueda rápida global**: pulse <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> en Windows y Linux) en cualquier parte de DocBits y escriba *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-es.png" alt="La búsqueda rápida global salta a Validación de facturas electrónicas"><figcaption><p>Escriba «e-invoice» en la búsqueda rápida para saltar directamente al interruptor.</p></figcaption></figure>

Para la conversión fiscal en el ERP, consulte [Asignar categorías de IVA de facturas electrónicas a códigos ERP](tax-code-mapping.md).
