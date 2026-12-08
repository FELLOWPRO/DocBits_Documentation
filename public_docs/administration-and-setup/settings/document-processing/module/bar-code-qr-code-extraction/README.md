# Extracción de Códigos de Barras / QR

## **Descripción general**

Este módulo extrae información de **códigos de barras y códigos QR** incrustados en los documentos durante el procesamiento. Un único interruptor activa la extracción de ambos tipos de código. Los valores extraídos pueden utilizarse para la conciliación, la validación y la exportación, para asignar un valor a un campo y para dividir escaneos de varias páginas en documentos independientes.

{% hint style="info" %}
**Relacionado:** Para leer manualmente un valor de código de barras/QR al validar un documento y asignarlo a un campo, consulte [Asignación por código de barras](../barcode-assignment.md).
{% endhint %}

## Cómo habilitar la Extracción de Códigos de Barras / QR

Para activar la función Bar-Code / QR Code Extraction, siga estos pasos:

1. **Abra Settings**:
   * Desde el Dashboard, vaya a **Settings**.
   * Seleccione **Document Processing** (grupo **Document Processing** de la barra lateral), después **Module** y abra **Document Integration**.
2. **Active la función**:
   * En la tarjeta **Document Type**, localice la opción **Bar-Code/QR Code extraction**.
   * Mueva el interruptor para activarla. Aparece entonces el campo **Select**; elija los tipos de código que DocBits debe leer.

## **Tipos de código admitidos**

DocBits admite la extracción de los siguientes tipos de código:

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**&#x20;
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Estándares de Pagos mediante QR

Además de la decodificación genérica de QR, DocBits reconoce **siete estándares distintos de códigos QR de pago** y extrae automáticamente sus campos de pago a la respuesta de la API del documento. Cada estándar incluye su propio prefijo de campo (por ejemplo, `swissqr_*`, `girocode_*`), de modo que los valores están disponibles para la conciliación, la validación y la exportación sin decodificación manual.

| # | Estándar | Región | Prefijo de campo | Uso típico |
|---|----------|--------|------------------|------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Suiza | `swissqr_*` | Toda factura suiza desde 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | Pagos SEPA |
| 3 | [SPAYD / SPD](spayd.md) | CZ, parcialmente SK | `spayd_*` | Estándar de la Asociación Bancaria Checa |
| 4 | [PagoPA](pagopa.md) | IT (administración pública) | `pagopa_*` | Obligatorio en facturas de la PA italiana |
| 5 | [URIs de pagos cripto](crypto-uris.md) | Global (cripto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK y más | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Arabia Saudita | `zatca_*` | Obligatorio en toda factura del KSA |

**La detección es automática.** Cada cadena QR decodificada se inspecciona por su prefijo mágico (p. ej. `SPC\n0200` para Swiss QR Bill v2.0 o `PAGOPA|002|` para PagoPA) y solo los estándares reconocidos se analizan en campos estructurados.

## Asignación de códigos de barras

La asignación de códigos de barras permite a los validadores asignar un valor de código de barras extraído a un campo del documento, como Número de PO o Número de factura, durante la validación de campos. Tiene su propio interruptor en **Settings → Document Processing → Module**. Consulte [Asignación por código de barras](../barcode-assignment.md).

## Dividir documentos por código de barras / QR

Puede dividir un documento de varias páginas en documentos independientes cada vez que una página lleve un código de barras coincidente.

1. Vaya a **Settings → Document Processing → Classification and Extraction**.
2. Localice la opción **Document Splitting**.
3. En **Split**, seleccione **Split by Barcode / QR Code**.
4. En **Barcode Type**, elija uno o varios de los tipos de código admitidos indicados arriba.
5. En **Barcode Pattern**, defina el patrón que activa una división. Puede ser una cadena fija o una expresión regular, por ejemplo `^INV\d{6}$` para detectar códigos de barras como `INV123456`.

Durante el procesamiento, cada página que contiene un código de barras coincidente inicia un **documento nuevo**.
