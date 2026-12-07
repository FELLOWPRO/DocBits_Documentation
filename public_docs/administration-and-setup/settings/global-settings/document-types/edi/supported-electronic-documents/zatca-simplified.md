---
description: Soporte de documentos electrónicos ZATCA SIMPLIFIED en DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA es la autoridad tributaria de Arabia Saudí (Zakat, Tax and Customs Authority). DocBits lee, previsualiza y asigna archivos XML UBL 2.1 de ZATCA. No firma facturas, no las somete a autorización (clearance) de ZATCA ni las notifica a ZATCA; esos pasos corresponden al sistema del emisor. Para las cuatro etiquetas de ZATCA y la comprobación de la configuración, consulte la guía del país: [Arabia Saudí](saudi-arabia.md).
{% endhint %}

| Propiedad            | Valor                        |
| -------------------- | ---------------------------- |
| **País / Región**    | Arabia Saudí                 |
| **Tipos de documento** | Factura fiscal simplificada |
| **Formato**          | XML UBL 2.1                  |
| **Estándar**         | ZATCA Simplified Tax Invoice |

La factura fiscal simplificada de ZATCA se utiliza en las transacciones B2C en Arabia Saudí cuyo importe total (IVA incluido) no supera los 1.000 SAR. A diferencia de las facturas fiscales estándar, las facturas simplificadas no requieren la identificación del comprador, pero deben incluir un código QR con la información del vendedor codificada en TLV, el importe del IVA y la marca de tiempo. Las facturas simplificadas se notifican a ZATCA después de su emisión, en un plazo de 24 horas; las facturas estándar se someten a autorización (clearance) antes de compartirse (véase [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Estado de soporte

| Componente           | Estado        |
| -------------------- | ------------- |
| Vista previa         | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación       | ✅ Compatible |

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Vista previa de factura ZATCA Simplified en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura ZATCA Simplified de Arabia Saudí</p></figcaption></figure>

## Relacionados

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Guía de Arabia Saudí](saudi-arabia.md)
* [Documentos electrónicos compatibles](./)
