---
description: Compatibilidad de DocBits con el documento electrónico MEXICO CFDI 3.3
---

# 🇲🇽 MEXICO CFDI 3.3

Utilice esta página para los archivos CFDI mexicanos de la versión 3.3. Esta versión ha sido sustituida por [CFDI 4.0](mexico-cfdi-4-0.md); la encontrará sobre todo en facturas históricas.

{% hint style="info" %}
Compruebe el espacio de nombres, la versión y el atributo `TipoDeComprobante` del archivo para saber qué tipo de documento y qué versión tiene. Una nota de crédito no se reconoce solo por un importe negativo. Leer un archivo no envía nada al SAT, y un archivo leído correctamente no es una prueba de que el SAT lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                              |
| ---------------------- | -------------------------------------------------- |
| **País / Región**      | México                                             |
| **Tipos de documento** | Factura, Nota de crédito, Recibo de pago           |
| **Formato**            | XML                                                |
| **Estándar**           | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 es la generación anterior del estándar mexicano de comprobante fiscal digital emitido por el SAT (Servicio de Administración Tributaria). Aunque fue sustituida por CFDI 4.0, muchas facturas históricas siguen utilizando esta versión. Incluye el UUID (folio fiscal), los identificadores RFC y los cálculos de impuestos IEPS/IVA.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `MEXICO CFDI 3.3`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de México](mexico.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Vista previa de la factura México CFDI 3.3 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura CFDI 3.3 de México</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de México](mexico.md)
