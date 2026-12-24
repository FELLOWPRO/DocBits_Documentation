# Líneas de detalle en la exportación

Lo que ocurre con la tabla de líneas de detalle cuando un documento se aprueba y se exporta depende del método de exportación. Esta página explica qué columnas salen de DocBits, cuáles son obligatorias y por qué una exportación puede mostrar menos líneas que la pantalla de validación.

## Dos tipos de exportación

Los nombres de los métodos de exportación de la tabla son los identificadores técnicos de los tipos de exportación que configura en [Exportar](.). Los métodos JSON/XML (webhook, SFTP) envían la tabla tal cual. Los métodos de Infor envían lo que DocBits deriva de ella para el ERP.

| Método de exportación | Qué se envía de la tabla |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | La tabla tal como está en la pantalla de validación: todas las [columnas de tabla](../../global-settings/document-types/table-columns/README.md) no ocultas de todas las filas, con valor, valor formateado y confianza. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (BOD de Infor ERP / SAP) | No la tabla en bruto. DocBits construye a partir de ella **líneas de recepción** y **líneas de coste** (ver más abajo) y las asigna a los campos del BOD con el mapeo configurado en [Exportación a INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Líneas de recepción y líneas de coste (exportaciones a Infor)

Una línea de factura en el ERP es o bien una **línea de recepción**, que liquida una recepción de orden de compra, o bien una **línea de coste**, que contabiliza un importe en una cuenta contable con dimensiones. DocBits lo decide por cada línea de la factura:

* Las **líneas de recepción** proceden de la **coincidencia de PO**. Cada línea de factura que se ha emparejado con una línea de PO (Panel → PO Match, o automáticamente con *PO auto match*) se convierte en una línea de recepción que lleva el número de PO, la línea de PO, la línea de recepción y la cantidad y el importe emparejados. Una factura sin coincidencia de PO **no tiene líneas de recepción**; la vista previa de la exportación muestra entonces `receipt_lines: []`, lo cual es correcto y no un error.
* Las **líneas de coste** proceden del **registro contable** que crea el paso de contabilidad de costes (o Auto Accounting): cuenta contable, dimensiones, importe y cantidad por línea. Una factura sin registro contable no tiene líneas de coste.
* Las **líneas de impuestos** se construyen a partir de los importes de impuestos de la cabecera, no de la tabla.

Por tanto, en las exportaciones a Infor, la tabla de líneas de detalle es la *entrada* para la coincidencia de PO y la contabilidad; lo que recibe el ERP es el resultado de esos dos pasos. Una línea que no está ni emparejada con una PO ni contabilizada no llega al ERP.

{% hint style="warning" %}
Para que la coincidencia de PO funcione, la tabla debe tener las columnas predeterminadas **item number, unit price, quantity and total amount**. Si una de ellas está oculta, la pantalla de validación muestra *Line Item Table is missing Mandatory column for PO* y no se pueden construir líneas de recepción.
{% endhint %}

## Columnas obligatorias y el cuadro de diálogo de aprobación

Antes de que un documento pueda aprobarse, DocBits comprueba la tabla:

1. Toda columna marcada como **Is Required** (**Settings → Document Types → Table Columns**) debe tener un valor en todas las filas.
2. Toda fila debe superar la **comprobación del total de línea**: `total = quantity × unit price + charges − discount` dentro de la tolerancia permitida. Las reglas de validación incluidas permiten 0,02; la comprobación integrada, que se usa cuando las reglas de validación están desactivadas, permite 0,05 de forma predeterminada. Las filas que fallan se marcan; el mensaje indica el valor esperado y el real.
3. La **suma de los totales de línea** se compara con el importe neto de la cabecera. Una diferencia genera una advertencia, que retiene el documento hasta que seleccione **Reconocer**.

El cuadro de diálogo de aprobación lista lo que todavía falta. Con **Saltar validación de tabla** (Tipos de documentos → Más ajustes), un administrador puede hacer que la tabla de un tipo de documento se trate como válida; los totales de línea y las columnas obligatorias dejan entonces de bloquear el documento, aunque sus mensajes pueden seguir apareciendo en las filas. Las comprobaciones de cabecera se mantienen.

Detalles de los mensajes: [Solución de problemas de extracción de tablas](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#mensajes-en-la-tabla).

## Tabla vacía

* Las **exportaciones JSON / XML** omiten una tabla sin filas. Si el documento no tiene otra tabla, el JSON estándar contiene `tables: []`. El sistema receptor debe saber manejar la ausencia de una tabla.
* Las **exportaciones a Infor** sin líneas de recepción ni líneas de coste envían solo la cabecera y las líneas de impuestos. La mayoría de los ERP rechazan una factura sin líneas; configura Auto Accounting o una línea de coste predeterminada para esos tipos de documento, o dirígelos a otra exportación.
* Un tipo de documento **sin tabla** (ninguna tabla configurada) nunca envía datos de líneas; es lo esperado en tipos de documento como las confirmaciones de pedido, que se emparejan a nivel de cabecera.

## Comprobar antes de aprobar

Si el ERP informa de líneas que faltan, compruebe primero los dos datos de partida: ¿se emparejó la línea de la factura con una línea de pedido o existe para ella un registro contable? El soporte o su partner de DocBits también puede leer la vista previa de exportación del documento.

Para partners con acceso a la API o al MCP: la herramienta MCP `get_export_preview(doc_id)` devuelve un resumen. No es el archivo que se envía al ERP.

| Parte de la vista previa | Contenido |
| --- | --- |
| `fields` | Los campos de cabecera con valor y valor formateado |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Solo se rellenan con líneas de factura emparejadas con un pedido. Sin emparejamiento, las tres están vacías. |
| `invoice_data` → `header_charges` | Cargos a nivel de cabecera que resultan del emparejamiento con el pedido |
| `invoice_data` → `cost_lines` | La clave está presente, pero siempre vacía para la factura. DocBits crea las líneas de coste a partir del registro contable durante la exportación. |
| `debit_note_data`, `credit_note_data` | La misma estructura para notas de débito y de crédito. Aquí `cost_lines` puede contener diferencias del emparejamiento con el pedido. |

Por tanto, unas `cost_lines` vacías en la vista previa no demuestran que falte el registro contable, y unas `tax_lines` vacías no demuestran que la exportación no tenga líneas de impuestos. La vista previa no tiene ninguna entrada `tables`. Para las exportaciones JSON o XML, lea la tabla con `get_extracted_tables(doc_id)`.

## Páginas relacionadas

* [Exportar](.): configuraciones y métodos de exportación
* [Columnas de tabla](../../global-settings/document-types/table-columns/README.md)
* [Exportación a INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): mapeos de campos del BOD para líneas de recepción, de coste y de impuestos
