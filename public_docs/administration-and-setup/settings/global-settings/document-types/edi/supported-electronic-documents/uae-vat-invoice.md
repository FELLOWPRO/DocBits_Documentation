---
description: Soporte de documentos electrónicos UAE VAT INVOICE en DocBits
---

# 🇦🇪 UAE VAT INVOICE

<!-- edocs-country-scope -->

Utilice esta página cuando proveedores de los Emiratos Árabes Unidos envíen facturas de IVA estructuradas. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
Una asignación de facturas con IVA no significa que todas las publicaciones Peppol o PINT de los EAU sean compatibles. Confirme el contenido con su proveedor; las integraciones de entrega son independientes.
{% endhint %}

| Propiedad            | Valor                                   |
| -------------------- | --------------------------------------- |
| **País / Región**    | Emiratos Árabes Unidos                  |
| **Tipos de documento** | Factura fiscal, Factura fiscal simplificada |
| **Formato**          | XML                                     |
| **Estándar**         | FTA VAT Invoice (Autoridad Tributaria Federal) |

UAE VAT Invoice es el formato de factura alineado con los requisitos de la Autoridad Tributaria Federal (FTA). DocBits procesa documentos estructurados de factura de IVA que siguen la normativa de IVA de la FTA, incluida la identificación mediante TRN (Tax Registration Number, número de registro fiscal) y el cálculo del IVA (por ejemplo, al tipo general del 5 %).

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `UAE VAT INVOICE`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Emiratos Árabes Unidos](united-arab-emirates.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada independiente de nota de crédito para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, por lo que debe probar una nota de crédito representativa antes de confiar en ella.
* Solo se documenta la ruta XML para esta entrada. No se describen como compatibles los contenidos JSON.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Vista previa de UAE VAT Invoice en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una UAE VAT Invoice</p></figcaption></figure>

## Relacionados

* [Documentos electrónicos compatibles](./)
* [Guía de Emiratos Árabes Unidos](united-arab-emirates.md)
