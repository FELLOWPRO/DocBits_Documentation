# Swiss QR Bill

{% hint style="info" %}
Esta página es una referencia de los nombres de los campos extraídos, que se devuelven en la respuesta de la API del documento. Es útil sobre todo para los partners de integración y para asignar campos en exportaciones y validaciones.
{% endhint %}

## Descripción general

La **Swiss QR Bill** es el estándar nacional de comprobantes de pago que, desde el 30 de junio de 2020, ha reemplazado a las tradicionales boletas naranjas y rojas suizas. Toda factura nacional suiza — de proveedores de servicios públicos, aseguradoras o socios comerciales — lleva hoy un código Swiss QR Bill. DocBits lo decodifica automáticamente y expone cada campo de pago en la respuesta de la API.

### Resumen de la funcionalidad

Las Swiss QR Bills siguen el estándar de pagos **ISO 20022** y se emiten en dos versiones: **v1.0** (despliegue inicial) y **v2.0** (actual). El extractor de DocBits soporta ambas. Los payloads reconocidos se decodifican en un conjunto completo de campos — acreedor, deudor, IBAN / QR-IBAN, importe, divisa, tipo de referencia (QRR, SCOR o NON), mensajes estructurados y libres, y esquemas de pago alternativos.


***

### Detección

- Prefijo mágico: `SPC\n0100` (v1.0) o `SPC\n0200` (v2.0)
- Compatible con ISO 20022
- El parser también expone `alt-schemes` (esquemas de pago alternativos) cuando están presentes

### Campos extraídos

Todos los campos usan el prefijo `swissqr_`:

| Campo | Descripción |
|-------|-------------|
| `swissqr_account` | IBAN o QR-IBAN del acreedor |
| `swissqr_creditor_name` | Nombre del acreedor |
| `swissqr_creditor_street` | Calle / línea de dirección del acreedor |
| `swissqr_creditor_city` | Ciudad del acreedor |
| `swissqr_creditor_postal_code` | Código postal del acreedor |
| `swissqr_creditor_country` | País del acreedor (ISO 3166 alpha-2) |
| `swissqr_debtor_name` | Nombre del deudor (si está impreso) |
| `swissqr_debtor_street`, `swissqr_debtor_city`, `swissqr_debtor_postal_code`, `swissqr_debtor_country` | Dirección del deudor |
| `swissqr_amount` | Importe (decimal) |
| `swissqr_currency` | Divisa (ISO 4217) — normalmente `CHF` o `EUR` |
| `swissqr_reference` | Referencia estructurada (QRR o SCOR) |
| `swissqr_reference_type` | `QRR`, `SCOR` o `NON` |
| `swissqr_unstructured_message` | Texto libre de concepto |
| `swissqr_bill_information` | Información estructurada de facturación (S1 / Swico) |
| `swissqr_alt_schemes` | Procedimientos alternativos (si están presentes) |

### Ejemplo de respuesta de la API

```json
{
  "swissqr_account": "CH4431999123000889012",
  "swissqr_creditor_name": "Robert Schneider AG",
  "swissqr_creditor_street": "Rue du Lac 1268",
  "swissqr_creditor_city": "Biel",
  "swissqr_creditor_postal_code": "2501",
  "swissqr_creditor_country": "CH",
  "swissqr_amount": 1949.75,
  "swissqr_currency": "CHF",
  "swissqr_reference": "210000000003139471430009017",
  "swissqr_reference_type": "QRR",
  "swissqr_unstructured_message": "Bill No. 3139 for services 2026"
}
```

### Cómo habilitar la función

No se requiere ninguna configuración específica del estándar. El análisis está cubierto por el interruptor general del módulo **Extracción de códigos de barras/códigos QR**. Consulte [Cómo habilitar la Extracción de Códigos de Barras / QR](README.md#como-habilitar-la-extraccion-de-codigos-de-barras-qr) para ver los pasos y la [descripción general de todos los estándares de códigos QR de pago](README.md#estandares-de-pagos-mediante-qr).

<figure><img src="../../../../../.gitbook/assets/swiss-qr-extraction-es-11643.png" alt="La extracción está activada y QRCODE figura entre los formatos seleccionados."><figcaption><p>Para las facturas QR suizas, compruebe que QRCODE esté seleccionado. Mantenga los demás formatos que utilice su equipo.</p></figcaption></figure>
