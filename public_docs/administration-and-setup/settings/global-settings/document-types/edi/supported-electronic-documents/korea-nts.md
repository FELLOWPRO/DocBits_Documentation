---
description: Compatibilidad de DocBits con el documento electrónico KOREA NTS
---

# 🇰🇷 KOREA NTS

Utilice esta página cuando reciba documentos fiscales coreanos con la estructura XML del Servicio Nacional de Impuestos (NTS). DocBits lee el XML como datos estructurados y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
DocBits lee el archivo, lo muestra en la vista previa y rellena los campos de la factura. No envía nada a la plataforma fiscal coreana, y un archivo leído correctamente no es una prueba de que la plataforma fiscal coreana lo haya aceptado. Korea NTS y [Korea E-Tax Invoice](korea-e-tax-invoice.md) son entradas independientes sin número de publicación, así que compare la estructura XML de su archivo con la entrada.
{% endhint %}

| Propiedad              | Valor                                |
| ---------------------- | ------------------------------------ |
| **País / Región**      | Corea del Sur                        |
| **Tipos de documento** | Factura fiscal, Recibo de caja       |
| **Formato**            | XML                                  |
| **Estándar**           | NTS (Servicio Nacional de Impuestos) |

Korea NTS hace referencia al sistema más amplio de documentos electrónicos del Servicio Nacional de Impuestos, que abarca facturas fiscales, recibos de caja y otros documentos de carácter fiscal. DocBits procesa los documentos NTS y extrae todos los campos estándar, incluidos los números de registro mercantil, los valores de suministro y los importes de impuestos.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `KOREA NTS`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Corea del Sur](korea.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* La entrada no tiene número de publicación. Haga coincidir la estructura XML real de su archivo y pruebe documentos representativos.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Vista previa de la factura Korea NTS en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Korea NTS</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Corea del Sur](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)
