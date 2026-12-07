---
description: Soporte de documentos electrónicos VIETNAM E-INVOICE en DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

<!-- edocs-country-scope -->

{% hint style="info" %}
Las facturas electrónicas de Vietnam proceden de distintos proveedores de facturación y plataformas fiscales, y su estructura XML puede diferir. La etiqueta no indica una publicación, así que compruebe el espacio de nombres y el esquema del archivo que recibe. Para las comprobaciones de configuración, consulte la guía del país: [Vietnam](vietnam.md).
{% endhint %}

| Propiedad            | Valor                                                 |
| -------------------- | ----------------------------------------------------- |
| **País / Región**    | Vietnam                                               |
| **Tipos de documento** | Factura                                             |
| **Formato**          | XML                                                   |
| **Estándar**         | Vietnamese E-Invoice (Decreto 123/2020, Circular 78/2021) |

Vietnam E-Invoice es el estándar de facturación electrónica impuesto por la Dirección General de Impuestos mediante el Decreto 123/2020 y la Circular 78/2021. Las empresas de Vietnam emiten facturas electrónicas que se transmiten al sistema de la autoridad tributaria y son validadas por este, y cada factura lleva un código de verificación único. Utilice esta entrada para las facturas electrónicas XML recibidas de proveedores vietnamitas. DocBits lee los datos de la factura del archivo XML.

## Estado de soporte

| Componente           | Estado        |
| -------------------- | ------------- |
| Vista previa         | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación       | ✅ Compatible |

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Vista previa de Vietnam E-Invoice en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una Vietnam E-Invoice</p></figcaption></figure>

## Relacionados

* [Guía de Vietnam](vietnam.md)
* [Documentos electrónicos compatibles](./)
