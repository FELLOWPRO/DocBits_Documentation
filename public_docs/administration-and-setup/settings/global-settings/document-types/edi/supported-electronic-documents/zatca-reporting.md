---
description: Soporte de documentos electrónicos ZATCA REPORTING en DocBits
---

# 🇸🇦 ZATCA REPORTING

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA es la autoridad tributaria de Arabia Saudí (Zakat, Tax and Customs Authority). DocBits lee, previsualiza y asigna archivos XML UBL 2.1 de ZATCA. No firma facturas, no las somete a autorización (clearance) de ZATCA ni las notifica a ZATCA; esos pasos corresponden al sistema del emisor. Para las cuatro etiquetas de ZATCA y la comprobación de la configuración, consulte la guía del país: [Arabia Saudí](saudi-arabia.md).
{% endhint %}

| Propiedad            | Valor                                 |
| -------------------- | ------------------------------------- |
| **País / Región**    | Arabia Saudí                          |
| **Tipos de documento** | Factura notificada                  |
| **Formato**          | XML UBL 2.1                           |
| **Estándar**         | ZATCA Reporting (integración de la fase 2) |

ZATCA Reporting es la etiqueta de las facturas tratadas en el proceso de la fase 2 (integración), en el que las facturas se envían a la plataforma de ZATCA. «Factura notificada» describe el estado de procesamiento de una factura, no un tipo de factura independiente.

## En qué se diferencia de las demás variantes

* Las facturas simplificadas (a consumidores, B2C; véase [ZATCA SIMPLIFIED](zatca-simplified.md)) se notifican a ZATCA después de su emisión, en un plazo de 24 horas.
* Las facturas estándar (entre empresas, B2B; véase [ZATCA TAX INVOICE](zatca-tax-invoice.md)) se someten a autorización (clearance) a través de la plataforma de ZATCA antes de compartirse con el comprador.

DocBits lee el XML de una factura notificada y extrae sus campos. DocBits no comprueba si una factura se ha autorizado o notificado realmente.

## Estado de soporte

| Componente           | Estado        |
| -------------------- | ------------- |
| Vista previa         | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación       | ✅ Compatible |

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Vista previa de factura ZATCA Reporting en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura ZATCA Reporting de Arabia Saudí</p></figcaption></figure>

## Relacionados

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guía de Arabia Saudí](saudi-arabia.md)
* [Documentos electrónicos compatibles](./)
