---
description: Soporte de documentos electrónicos ZATCA TAX INVOICE en DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA es la autoridad tributaria de Arabia Saudí (Zakat, Tax and Customs Authority). DocBits lee, previsualiza y asigna archivos XML UBL 2.1 de ZATCA. No firma facturas, no las somete a autorización (clearance) de ZATCA ni las notifica a ZATCA; esos pasos corresponden al sistema del emisor. Para las cuatro etiquetas de ZATCA y la comprobación de la configuración, consulte la guía del país: [Arabia Saudí](saudi-arabia.md).
{% endhint %}

| Propiedad            | Valor                      |
| -------------------- | -------------------------- |
| **País / Región**    | Arabia Saudí               |
| **Tipos de documento** | Factura fiscal estándar  |
| **Formato**          | XML UBL 2.1                |
| **Estándar**         | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice es la factura fiscal estándar entre empresas (B2B) del sistema saudí de facturación electrónica. Requiere la identificación completa del comprador y del vendedor (incluidos los números de registro de IVA) y líneas detalladas con los cálculos de IVA. El emisor debe someterla a autorización (clearance) a través de la plataforma de ZATCA antes de compartirla con el comprador.

Las facturas simplificadas a consumidores (B2C) utilizan en su lugar [ZATCA SIMPLIFIED](zatca-simplified.md).

## Estado de soporte

| Componente           | Estado        |
| -------------------- | ------------- |
| Vista previa         | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación       | ✅ Compatible |

## Relacionados

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Guía de Arabia Saudí](saudi-arabia.md)
* [Documentos electrónicos compatibles](./)
