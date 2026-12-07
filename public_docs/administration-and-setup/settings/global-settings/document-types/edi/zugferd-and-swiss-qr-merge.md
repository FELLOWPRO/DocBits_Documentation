# Mapeo de campos ZUGFeRD + Swiss QR Code

## Visión general

Muchas facturas suizas son PDF que contienen tanto datos XML ZUGFeRD como un Swiss QR Code. DocBits lee ambas fuentes y las fusiona, de modo que los datos de pago, como el IBAN, el importe y la referencia de pago, estén completos aunque el XML deje un campo vacío. Los valores del XML nunca se sobrescriben.

Utilice esta página para entender qué fuente rellena cada campo y qué comprobar si falta un campo de pago o procede de una fuente inesperada.

## Requisitos previos

* Active **Configuración → Procesamiento de Documentos → Módulo → Extracción de Códigos de Barras / QR**. Sin ello, DocBits no lee el código QR y solo se utiliza el XML ZUGFeRD. Consulte [Extracción de Códigos de Barras / QR](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* La factura debe ser un PDF con XML ZUGFeRD incrustado y un Swiss QR Bill. Para el propio código QR, consulte [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Cómo funciona

1. **Extracción del XML ZUGFeRD:** DocBits extrae primero los campos del XML ZUGFeRD incrustado.
2. **Detección del Swiss QR Code:** el servicio de códigos de barras detecta y analiza el código Swiss QR.
3. **Fusión:** los campos vacíos se rellenan con los datos del Swiss QR. Los campos que ya tienen un valor se conservan.
4. **Trazabilidad:** los datos completos del código QR se almacenan con el documento en `qr_code_data`, de modo que puede comprobar de dónde procede un valor.

## Tabla de Mapeo de Campos

### Mapeo de Campos Swiss QR Code → DocBits

| Campo Swiss QR | Campo DocBits | Descripción |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN del acreedor (p. ej., CH9300762011...) |
| Amount | `total_amount` | Importe del pago (p. ej., 1234.56) |
| Currency | `currency` | Código de moneda (CHF o EUR) |
| Reference | `payment_reference` / `esr_reference` | Referencia QR o número ESR |
| Creditor.Name | `supplier_name` | Nombre de la empresa proveedora |
| Creditor.AddressLine1 | `supplier_address` | Dirección (calle) |
| Creditor.PostalCode | `supplier_plz` | Código postal |
| Creditor.City | `supplier_city` | Ciudad |
| Creditor.Country | `supplier_country` | Código de país (CH) |
| Debtor.Name | `company_name` | Nombre de la empresa receptora |
| Debtor.AddressLine1 | `company_street` | Dirección del receptor |
| Debtor.PostalCode | `company_plz` | Código postal del receptor |
| Debtor.City | `company_city` | Ciudad del receptor |

## Ejemplo: factura de muestra

### Documento de entrada

*   **PDF**: Factura con ZUGFeRD 1.0 XML incrustado + código de barras Swiss QR Code

### Datos extraídos del Swiss QR Code

<details>

<summary>Mostrar los datos QR extraídos (técnico)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Resultados de la extracción de campos

La columna **Método** muestra cómo se obtuvo cada valor (véanse los códigos más abajo).

| Campo | Valor | Fuente | Método |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Códigos de método de extracción

Cada campo extraído registra cómo se obtuvo su valor:

| Código de método | Descripción |
| :--- | :--- |
| **ED** | Documento electrónico: el valor procede del XML estructurado (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | El valor procede del código Swiss QR. |
| **OCR** | El valor se leyó de la página impresa mediante reconocimiento de texto. |
| **ML** | El valor lo encontró la extracción por aprendizaje automático. |

## Prioridad de fusión

1.  **ZUGFeRD XML** tiene la mayor prioridad (datos estructurados y fiables)
2.  **Swiss QR Code** rellena campos vacíos (garantizado preciso para datos de pago)
3.  **OCR/ML** usado para campos no presentes en fuentes electrónicas

## Variantes de Swiss QR Code compatibles

*   Formato Swiss QR Bill (ISO 20022)
*   Formato QR-IBAN (comienza con 30, 31)
*   Formato IBAN Estándar
*   Con/sin referencia estructurada (QRR, SCOR)
