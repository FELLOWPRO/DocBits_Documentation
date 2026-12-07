# SPAYD / Short Payment Descriptor (Checo)

{% hint style="info" %}
Esta página es una referencia de los nombres de los campos extraídos, que se devuelven en la respuesta de la API del documento. Es útil sobre todo para los partners de integración y para asignar campos en exportaciones y validaciones.
{% endhint %}

## Descripción general

**SPAYD** (Short Payment Descriptor), también conocido como **SPD**, es el estándar de código QR de pago definido por la Asociación Bancaria Checa. Se imprime prácticamente en todas las facturas empresariales checas y se utiliza parcialmente en Eslovaquia. DocBits decodifica los payloads SPAYD y devuelve la instrucción de pago completa — incluyendo los símbolos específicos checos (variable, specific, constant) — en la respuesta de la API del documento.

### Resumen de la funcionalidad

Un payload SPAYD es una lista de pares clave:valor separados por asteriscos. Los valores están codificados en porcentaje, de modo que los nombres de destinatario y los mensajes en UTF-8 se preservan. DocBits soporta la variante habitual `ACC` (IBAN más BIC opcional, separados por `+`), `ALT-ACC` (IBANs alternativos, separados por comas) y preserva cualquier clave desconocida específica del proveedor en un campo dedicado (`spayd_raw_pairs`), garantizando que los consumidores posteriores no pierdan datos.


***

### Detección

- Prefijo mágico: `SPD*1.0*`
- El payload es una lista separada por `*` de pares `KEY:value`, p. ej. `SPD*1.0*ACC:CZ5508000000001234567899*AM:480.55*CC:CZK`
- Los valores están **codificados en porcentaje** (RFC 3986)
- `ACC` puede contener `IBAN+BIC` (separados por `+`); `ALT-ACC` contiene IBANs alternativos separados por comas

### Campos extraídos

Todos los campos usan el prefijo `spayd_`:

| Campo | Descripción |
|-------|-------------|
| `spayd_iban` | IBAN principal (de `ACC`) |
| `spayd_bic` | BIC (de `ACC`, si está presente) |
| `spayd_alt_ibans` | Lista de IBANs alternativos (de `ALT-ACC`) |
| `spayd_amount` | Importe (decimal, de `AM`) |
| `spayd_currency` | Divisa (de `CC`, normalmente `CZK`) |
| `spayd_variable_symbol` | Símbolo variable (`VS`) — número de factura/referencia |
| `spayd_specific_symbol` | Símbolo específico (`SS`) |
| `spayd_constant_symbol` | Símbolo constante (`KS`) |
| `spayd_recipient_name` | Nombre del destinatario (de `RN`) |
| `spayd_due_date` | Fecha de vencimiento (de `DT`, `YYYYMMDD`) |
| `spayd_message` | Mensaje libre (de `MSG`) |
| `spayd_raw_pairs` | Pares `KEY:value` desconocidos o específicos del proveedor, preservados sin cambios |

### Ejemplo de respuesta de la API

```json
{
  "spayd_iban": "CZ5508000000001234567899",
  "spayd_amount": 480.55,
  "spayd_currency": "CZK",
  "spayd_variable_symbol": "2026041720",
  "spayd_constant_symbol": "0308",
  "spayd_recipient_name": "Moje firma, s.r.o.",
  "spayd_due_date": "20260507",
  "spayd_message": "Platba za fakturu 2026041720"
}
```

### Cómo habilitar la función

No se requiere ninguna configuración específica del estándar. El análisis está cubierto por el interruptor general del módulo **Bar-Code / QR Code Extraction**. Consulte [Cómo habilitar la Extracción de Códigos de Barras / QR](README.md) para ver los pasos y la [descripción general de todos los estándares de códigos QR de pago](README.md).
