---
description: Compatibilidad de DocBits con el documento electrónico MEXICO CFDI 4.0
---

# 🇲🇽 MEXICO CFDI 4.0

Utilice esta página para los archivos CFDI mexicanos de la versión 4.0, la versión actual del estándar. Los archivos más antiguos utilizan [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Compruebe el espacio de nombres, la versión y el atributo `TipoDeComprobante` del archivo para saber qué tipo de documento y qué versión tiene. Una nota de crédito no se reconoce solo por un importe negativo. Leer un archivo no envía nada al SAT, y un archivo leído correctamente no es una prueba de que el SAT lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                              |
| ---------------------- | -------------------------------------------------- |
| **País / Región**      | México                                             |
| **Tipos de documento** | Factura, Nota de crédito, Recibo de pago           |
| **Formato**            | XML                                                |
| **Estándar**           | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

CFDI 4.0 es la versión actual del estándar mexicano de comprobante fiscal digital. En comparación con [CFDI 3.3](mexico-cfdi-3-3.md), exige el nombre del receptor y su régimen fiscal, añade el campo de exportación e incluye el sello digital actualizado y la cadena de certificados del SAT.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `MEXICO CFDI 4.0`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de México](mexico.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Vista previa de la factura México CFDI 4.0 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura CFDI 4.0 de México</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de México](mexico.md)
