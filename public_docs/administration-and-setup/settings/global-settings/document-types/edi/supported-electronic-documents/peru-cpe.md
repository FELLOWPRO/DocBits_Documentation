---
description: Compatibilidad de DocBits con el documento electrónico PERU CPE (UBL 2.0, UBL 2.1 y Factura Electrónica)
---

# 🇵🇪 PERU CPE

Utilice esta página cuando los proveedores peruanos envíen comprobantes de pago electrónicos (CPE) como UBL XML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura. Esta página cubre las entradas CPE, CPE UBL 2.0, CPE UBL 2.1 y Factura Electrónica.

{% hint style="info" %}
Compruebe qué versión UBL y qué estructura de documento declara su archivo y compárelas con las entradas siguientes. Leer un archivo no envía nada a la SUNAT, y un archivo leído correctamente no es una prueba de que la SUNAT lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                    |
| ---------------------- | ---------------------------------------- |
| **País / Región**      | Perú                                     |
| **Tipos de documento** | Factura, Nota de crédito, Nota de débito |
| **Formato**            | UBL XML (2.0 y 2.1)                      |
| **Estándar**           | CPE (Comprobante de Pago Electrónico)    |

## Entradas y versiones

| Etiqueta de formato exacta | Significado | Tipos de documento |
| -------------------------- | ----------- | ------------------ |
| `PERU CPE` | Entrada genérica. CPE es el estándar peruano de comprobante de pago electrónico regulado por la SUNAT; DocBits admite las versiones UBL 2.0 y 2.1 utilizadas para la facturación electrónica en Perú. | Factura, Nota de crédito, Nota de débito |
| `PERU CPE UBL 2.0` | El formato anterior basado en UBL. La SUNAT ha pasado a UBL 2.1, pero muchos documentos existentes siguen utilizando esta versión. | Factura, Nota de crédito, Nota de débito |
| `PERU CPE UBL 2.1` | El formato actual. Utiliza OASIS UBL 2.1 con extensiones peruanas para la identificación con RUC, el cálculo del IGV (IVA) y las retenciones de detracción/retención. | Factura, Nota de crédito, Nota de débito |
| `PERU FACTURA ELECTRONICA` | El tipo de documento de factura electrónica dentro del sistema CPE de la SUNAT (código de tipo de documento 01, Factura), con serie, número correlativo y firma electrónica. | Factura |

## Cómo lo trata DocBits

Para facturas, cada entrada tiene clasificación, transformación, vista previa y rutas de extracción. La [guía de Perú](peru.md) enumera los componentes de configuración exactos. Para decidir qué entrada se aplica, lea en el archivo el espacio de nombres, el identificador de esquema o de personalización y la versión declarada. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Las notas de crédito y de débito figuran como tipos de documento de las entradas CPE. La lista de reglas solo contiene entradas de factura, así que pruebe notas de crédito y de débito representativas antes de confiar en ellas.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Vista previa de la factura Peru CPE en DocBits"><figcaption><p>Vista previa predeterminada de DocBits de una factura Peru CPE</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Perú](peru.md)
