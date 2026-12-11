# Ejemplos de factura electrónica

[Validación de facturas electrónicas con las reglas de KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

Esta página muestra el aspecto de una factura electrónica después de que DocBits la haya procesado y exportado a los sistemas de destino: el sistema de gestión documental (IDM), Infor ERP / SAP e Infor M3. Cada formato siguiente incluye un archivo de entrada de ejemplo que puede descargar y capturas de pantalla del resultado. Las capturas son ejemplos históricos de los sistemas externos; su idioma y diseño pueden diferir de su instalación, y sus propios campos dependen de su configuración de exportación. Para la asignación de campos de los formatos XRechnung CII, consulte la [descripción general de XRechnung](../xrechnung/README.md).

{% embed url="https://youtu.be/li8KjWO18eU" %}
Tutorial de factura electrónica de DocBits: procesar XRechnung y ZUGFeRD/Factur-X, validar datos y automatizar flujos de trabajo
{% endembed %}

| Formato | Sintaxis | Archivo de ejemplo | Capturas de la exportación |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | no disponible | más abajo en esta página |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | más abajo en esta página |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | más abajo en esta página |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | más abajo en esta página |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | más abajo en esta página |
| FacturX | CII (PDF con XML incrustado) | `extended.xml`, `Basic.xml` | más abajo en esta página |

## XRechnung 1.2 y 2.0

Archivo de ejemplo de **XRechnung UBL 1.2**:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Cómo se exporta el archivo (1.2)](xrechnung-1.2.md)

Archivo de ejemplo de **XRechnung UBL 2.0**:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Cómo se exporta el archivo (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

No hay ningún archivo de ejemplo disponible para esta versión.

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Vista de documento de Infor IDM con la pestaña Atributos, que muestra los campos de la factura, los datos del proveedor y la vista previa en PDF de una factura de ejemplo"><figcaption><p>Vista de documento de Infor IDM con la pestaña Atributos, que muestra los campos de la factura, los datos del proveedor y la vista previa en PDF de una factura de ejemplo</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Formulario de factura de compra recibida de Infor para una factura de ejemplo, con datos generales, fechas, importes y una pestaña de líneas de impuestos"><figcaption><p>Formulario de factura de compra recibida de Infor para una factura de ejemplo, con datos generales, fechas, importes y una pestaña de líneas de impuestos</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Lista de facturas de proveedor APS450 con la factura de ejemplo exportada por un importe de 1514,87 EUR"><figcaption><p>Lista de facturas de proveedor APS450 con la factura de ejemplo exportada por un importe de 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Archivo de ejemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Vista de documento de Infor IDM de la factura exportada, con vista previa en PDF y la pestaña Atributos con número de factura, fechas y totales"><figcaption><p>Vista de documento de Infor IDM de la factura exportada, con vista previa en PDF y la pestaña Atributos con número de factura, fechas y totales</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y la pestaña de líneas de impuestos por factura externa"><figcaption><p>Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y la pestaña de líneas de impuestos por factura externa</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Fila de la lista de facturas de proveedor de Infor M3 de un proveedor de ejemplo, con un importe de 357,00 EUR"><figcaption><p>Fila de la lista de facturas de proveedor de Infor M3 de un proveedor de ejemplo, con un importe de 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Archivo de ejemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Documento IDM con la pestaña de atributos, que muestra número de factura, fechas, pedido de compra, importes neto, de impuestos y total y un proveedor de ejemplo junto a la vista previa de la factura"><figcaption><p>Documento IDM con la pestaña de atributos, que muestra número de factura, fechas, pedido de compra, importes neto, de impuestos y total y un proveedor de ejemplo junto a la vista previa de la factura</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Factura de compra recibida en Infor ERP / SAP con datos de la factura, fechas, importes de 8.980,00 EUR y una línea de impuestos para el código de impuesto 004"><figcaption><p>Factura de compra recibida en Infor ERP / SAP con datos de la factura, fechas, importes de 8.980,00 EUR y una línea de impuestos para el código de impuesto 004</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Fila de la lista de facturas de proveedor de Infor M3 de una factura de ejemplo de un proveedor de ejemplo, importe 10686,20 EUR, tipo 20-Factura de proveedor"><figcaption><p>Fila de la lista de facturas de proveedor de Infor M3 de una factura de ejemplo de un proveedor de ejemplo, importe 10686,20 EUR, tipo 20-Factura de proveedor</p></figcaption></figure>

## XRechnung 3.0

Archivo de ejemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Vista de documento IDM con el PDF de la factura generado y la pestaña Atributos con número de factura, fechas, importes y moneda"><figcaption><p>Vista de documento IDM con el PDF de la factura generado y la pestaña Atributos con número de factura, fechas, importes y moneda</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y una línea de impuestos para Alemania"><figcaption><p>Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y una línea de impuestos para Alemania</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Fila de la lista de facturas de proveedor de Infor M3 con número de factura del proveedor, beneficiario, nombre del proveedor, importe en EUR y fechas"><figcaption><p>Fila de la lista de facturas de proveedor de Infor M3 con número de factura del proveedor, beneficiario, nombre del proveedor, importe en EUR y fechas</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Archivo de ejemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Atributos de documento de Infor de una factura de ejemplo, con los valores extraídos por DocBits"><figcaption><p>Atributos de documento de Infor de una factura de ejemplo, con los valores extraídos por DocBits</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y una línea de impuestos"><figcaption><p>Factura de compra recibida en Infor ERP / SAP con datos de la factura, importes y una línea de impuestos</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Fila de la cuadrícula de Infor de una factura de ejemplo con importe, nombre del proveedor e ID de correlación"><figcaption><p>Fila de la cuadrícula de Infor de una factura de ejemplo con importe, nombre del proveedor e ID de correlación</p></figcaption></figure>

## FacturX

Archivos de ejemplo: perfiles Extended y Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Exportación IDM de FacturX Extended"><figcaption><p>Exportación IDM de FacturX Extended</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Exportación de FacturX Extended a Infor ERP / SAP"><figcaption><p>Exportación de FacturX Extended a Infor ERP / SAP</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Exportación de FacturX Extended a Infor M3"><figcaption><p>Exportación de FacturX Extended a Infor M3</p></figcaption></figure>

### Basic

**Exportaciones al sistema de gestión documental (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Exportación IDM de FacturX Basic"><figcaption><p>Exportación IDM de FacturX Basic</p></figcaption></figure>

**Exportado a Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Exportación de FacturX Basic a Infor ERP / SAP"><figcaption><p>Exportación de FacturX Basic a Infor ERP / SAP</p></figcaption></figure>

**Exportado a Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Exportación de FacturX Basic a Infor M3"><figcaption><p>Exportación de FacturX Basic a Infor M3</p></figcaption></figure>
