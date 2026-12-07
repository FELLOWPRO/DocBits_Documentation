---
description: Soporte de documentos electrónicos ZATCA FATOORAH en DocBits
---

# 🇸🇦 ZATCA FATOORAH

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA es la autoridad tributaria de Arabia Saudí (Zakat, Tax and Customs Authority). DocBits lee, previsualiza y asigna archivos XML UBL 2.1 de ZATCA. No firma facturas, no las somete a autorización (clearance) de ZATCA ni las notifica a ZATCA; esos pasos corresponden al sistema del emisor. Para las cuatro etiquetas de ZATCA y la comprobación de la configuración, consulte la guía del país: [Arabia Saudí](saudi-arabia.md).
{% endhint %}

| Propiedad            | Valor                                                     |
| -------------------- | --------------------------------------------------------- |
| **País / Región**    | Arabia Saudí                                              |
| **Tipos de documento** | Factura (Fatoorah)                                      |
| **Formato**          | XML UBL 2.1                                               |
| **Estándar**         | ZATCA FATOORAH (Autoridad de Zakat, Impuestos y Aduanas) |

«Fatoorah» es el nombre de la plataforma y del programa de facturación electrónica de ZATCA en Arabia Saudí, no un tipo de factura independiente. La fase 1 (generación de facturas electrónicas) pasó a ser obligatoria en diciembre de 2022; la fase 2 (integración) exige la notificación en tiempo real a la plataforma de ZATCA.

## Cuándo utilizar esta entrada

Utilice `ZATCA FATOORAH` para las facturas UBL 2.1 de proveedores saudíes que DocBits reconoce con esta etiqueta. El tipo de factura de un archivo depende de la variante: utilice [ZATCA TAX INVOICE](zatca-tax-invoice.md) para las facturas estándar (entre empresas, B2B), [ZATCA SIMPLIFIED](zatca-simplified.md) para las facturas simplificadas (a consumidores, B2C) y [ZATCA REPORTING](zatca-reporting.md) para la variante de factura notificada. Si no está seguro de qué etiqueta corresponde a sus archivos, pruebe un archivo representativo y compruebe el resultado en Configuración → Tipos de documento → E-Doc.

## Estado de soporte

| Componente           | Estado        |
| -------------------- | ------------- |
| Vista previa         | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación       | ✅ Compatible |

## Relacionados

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guía de Arabia Saudí](saudi-arabia.md)
* [Documentos electrónicos compatibles](./)
