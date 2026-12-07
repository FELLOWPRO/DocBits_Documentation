# GiroCode (EPC069-12)

{% hint style="info" %}
Esta página es una referencia de los nombres de los campos extraídos, que se devuelven en la respuesta de la API del documento. Es útil sobre todo para los partners de integración y para asignar campos en exportaciones y validaciones.
{% endhint %}

## Descripción general

**GiroCode** es el código QR de pago SEPA definido por el European Payments Council en la especificación **EPC069-12**. Es el estándar de facto en las facturas de bancos alemanes y austríacos (Sparkasse, VR-Banken, Deutsche Bank, Commerzbank, PSA Austria) y también se utiliza en Países Bajos, Bélgica y Finlandia. DocBits decodifica ambas revisiones (**v001** y **v002**) y entrega el payload completo de pago SEPA en la respuesta de la API del documento.

### Resumen de la funcionalidad

Un GiroCode contiene todo lo necesario para iniciar una transferencia SEPA: BIC e IBAN del beneficiario, nombre, importe, propósito y una referencia de acreedor estructurada o un texto libre de concepto. DocBits normaliza el payload de modo que **los importes con `.` o `,` como separador decimal** — una desviación frecuente de la especificación por parte de generadores alemanes — se aceptan sin errores.


***

### Detección

- Prefijo mágico: `BCD\n001` (v001) o `BCD\n002` (v002)
- Payload estructurado por líneas según la especificación EPC069-12
- **v002** hace opcional el BIC cuando el IBAN pertenece al Espacio Único de Pagos en Euros

### Campos extraídos

Todos los campos usan el prefijo `girocode_`:

| Campo | Descripción |
|-------|-------------|
| `girocode_bic` | BIC del beneficiario (obligatorio en v001, opcional en v002 para el EEE) |
| `girocode_creditor_name` | Nombre del beneficiario |
| `girocode_iban` | IBAN del beneficiario |
| `girocode_amount` | Importe (decimal) — `.` y `,` aceptados |
| `girocode_currency` | Divisa (habitualmente `EUR`) |
| `girocode_purpose` | Código SEPA de propósito |
| `girocode_structured_reference` | Referencia estructurada del acreedor (ISO 11649 RF) |
| `girocode_unstructured_remittance` | Concepto libre |
| `girocode_version` | `001` o `002` |

### Ejemplo de respuesta de la API

Ejemplo con datos ficticios:

```json
{
  "girocode_bic": "TESTDEFFXXX",
  "girocode_creditor_name": "Example GmbH",
  "girocode_iban": "DE89370400440532013000",
  "girocode_amount": 227.01,
  "girocode_currency": "EUR",
  "girocode_unstructured_remittance": "38710498001705 - QR",
  "girocode_version": "002"
}
```

### Cómo habilitar la función

No se requiere ninguna configuración específica del estándar. El análisis está cubierto por el interruptor general del módulo **Bar-Code / QR Code Extraction**. Consulte [Cómo habilitar la Extracción de Códigos de Barras / QR](README.md) para ver los pasos y la [descripción general de todos los estándares de códigos QR de pago](README.md).
