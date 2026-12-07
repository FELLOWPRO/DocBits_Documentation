---
description: Soporte de documentos electrónicos URUGUAY E-NOTA CREDITO en DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

<!-- edocs-country-scope -->

{% hint style="info" %}
Utilice esta entrada para las notas de crédito emitidas en el sistema CFE de Uruguay. Para la lista completa de formatos de Uruguay, las versiones y la comprobación de la configuración, consulte la guía del país: [Uruguay](uruguay.md).
{% endhint %}

| Propiedad            | Valor                            |
| -------------------- | -------------------------------- |
| **País / Región**    | Uruguay                          |
| **Tipos de documento** | Nota de crédito (e-Nota de Crédito) |
| **Formato**          | XML                              |
| **Estándar**         | e-Nota de Crédito (CFE tipo 112) |

Uruguay e-Nota de Crédito es la nota de crédito electrónica dentro del sistema CFE, identificada con el código de tipo 112. Se utiliza para ajustar o anular e-Facturas emitidas previamente y debe hacer referencia al documento original.

## Qué hace DocBits con él

DocBits reconoce el documento como nota de crédito (clasificación propia). La extracción de campos, la transformación y la vista previa utilizan las rutas compartidas de factura; no existe un paquete independiente de nota de crédito para esta etiqueta. Antes de confiar en ella, compruebe con un archivo representativo que la asignación de factura o nota de crédito que se está utilizando en su organización produce los valores correctos (importes, impuestos, referencia a la e-Factura original). La entrada relacionada [URUGUAY CFE](uruguay-cfe.md) cubre la propia factura.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Vista previa de una e-Nota de Crédito de Uruguay en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una e-Nota de Crédito de Uruguay</p></figcaption></figure>

## Relacionados

* [Guía de Uruguay](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Documentos electrónicos compatibles](./)
