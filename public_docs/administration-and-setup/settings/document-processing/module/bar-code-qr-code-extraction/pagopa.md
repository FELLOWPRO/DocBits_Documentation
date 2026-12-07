# PagoPA

{% hint style="info" %}
Esta página es una referencia de los nombres de los campos extraídos, que se devuelven en la respuesta de la API del documento. Es útil sobre todo para los partners de integración y para asignar campos en exportaciones y validaciones.
{% endhint %}

## Descripción general

**PagoPA** es el estándar de QR de pago de la administración pública italiana. Cada factura emitida por un organismo de la PA italiana (municipios, universidades, sanidad, autoridades tributarias) lleva un código QR PagoPA. DocBits decodifica el payload y devuelve los cuatro campos de pago obligatorios en la respuesta de la API del documento.

### Resumen de la funcionalidad

Los payloads PagoPA son compactos y estrictamente estructurados: exactamente **seis segmentos separados por pipe** en una sola línea (los dos segmentos de prefijo `PAGOPA|002` seguidos de cuatro campos de datos). Los importes están codificados en **céntimos** (entero) y el extractor los convierte automáticamente en euros decimales. Los ceros iniciales del `codice_avviso` (aviso de pago de 18 dígitos) se preservan — no debe analizarse nunca como entero, puesto que se trata de un identificador de ancho fijo.


***

### Detección

- Prefijo mágico: `PAGOPA|002|`
- Exactamente **cuatro campos de datos** tras el prefijo `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Solo EUR** — ninguna otra divisa es válida según la especificación

### Campos extraídos

Todos los campos usan el prefijo `pagopa_`:

| Campo | Descripción |
|-------|-------------|
| `pagopa_codice_avviso` | Aviso de pago de 18 dígitos — ceros iniciales preservados (cadena) |
| `pagopa_fiscal_code_creditor` | Código fiscal del acreedor, 11 dígitos (cadena) |
| `pagopa_amount_cents` | Importe en céntimos (entero) |
| `pagopa_amount` | Importe en euros (decimal, derivado de `pagopa_amount_cents`) |
| `pagopa_auth` | Indicador opcional de auth/versión del payload |

### Ejemplo de respuesta de la API

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Cómo habilitar la función

No se requiere ninguna configuración específica del estándar. El análisis está cubierto por el interruptor general del módulo **Bar-Code / QR Code Extraction**. Consulte [Cómo habilitar la Extracción de Códigos de Barras / QR](README.md) para ver los pasos y la [descripción general de todos los estándares de códigos QR de pago](README.md).
