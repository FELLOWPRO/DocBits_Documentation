# Códigos del informe de validación

Busque el código en el informe y abra la línea indicada del XML. Resuelva primero los errores de lectura, ya que pueden impedir otras comprobaciones.

[Informe de validación](validation-report.md)

## Archivo y XML adjunto

| Código | Qué hacer |
| --- | --- |
| `PDF-UNREADABLE` | Abra el PDF original. Si está dañado, solicite otra copia. |
| `PDFA-NOT-A3` | Compruebe la versión de PDF/A. Si es necesario, solicite un PDF/A-3. |
| `FX-AF-MISSING` | Pida al proveedor que vuelva a generar el PDF con el XML de factura adjunto. |
| `XML-PARSE` | Revise la línea y la columna. Si una etiqueta es incorrecta, pida que corrijan el XML. |
| `XSD-VALIDATION-ERROR` | La estructura no coincide con el esquema. Envíe al proveedor el elemento y la ruta XML. |

## Versión y alcance de la validación

| Código | Qué hacer |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Compare la versión declarada con las admitidas para el tipo de documento. |
| `VAL-PROFILE-NOT-ALLOWED` | Compruebe el perfil ZUGFeRD o Factur-X con el administrador. |
| `VAL-VERSION-NO-BUNDLE` | Faltan las reglas de esta versión. No se comprobó el esquema ni las reglas de negocio. Puede ocurrir con XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | El formato no tiene reglas disponibles. Este hallazgo por sí solo no bloquea la factura. Consulte al administrador. |
| `VAL-RULES-NOT-CHECKED` | No se aplicaron reglas de negocio. Comunique al administrador el formato, el perfil y la hora del control. |

## Identificación e importes

| Código | Qué hacer |
| --- | --- |
| `BR-CO-26` | Solicite al menos un identificador del vendedor en el XML (BT-29, BT-30 o BT-31). |
| `BR-DE-15` | Falta la referencia del comprador (BT-10). Indique al proveedor qué valor debe incluir. |
| `VAL-BUYER-REFERENCE-MISSING` | Su organización exige la referencia del comprador para este formato. Revise el asistente. |
| `VAL-AMOUNT-SUM-MISMATCH` | Compare el total con la suma calculada y la tolerancia de redondeo. |

## Datos bancarios e impuestos

| Código | Qué hacer |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Los dígitos de control del IBAN no coinciden. Pida al proveedor que lo verifique. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Compare el prefijo del IBAN con la restricción de país. |
| `VAL-BIC-MISSING` | Falta el BIC exigido para la transferencia. Compruebe el medio de pago. |
| `VAL-BIC-INVALID` | Solicite al proveedor que compruebe el formato del BIC. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Revise si acepta la inversión del sujeto pasivo (`AE`). |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Revise la opción para entregas intracomunitarias (`K`). |

Si cambia un ajuste, reinicie el procesamiento. Si el proveedor corrige la factura, tramite el nuevo archivo como un documento aparte.

[Siguiente paso y rechazar un documento](validation-next-step-and-reject.md)
