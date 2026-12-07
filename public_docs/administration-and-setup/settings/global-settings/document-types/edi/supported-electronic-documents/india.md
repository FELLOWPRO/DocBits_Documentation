---
description: "India GST E-Invoice y GST CreditNote tienen entradas independientes."
---

# India

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para la India, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de la India.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

India GST E-Invoice y GST CreditNote tienen entradas independientes.

**Sintaxis:** XML

El adaptador documentado procesa XML SignedInvoice. No dé por hecho que el JSON original de IRP, una imagen QR o un PDF escaneado siguen la misma ruta de extracción.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `INDIA GST CREDITNOTE` | Nota de crédito |
| `INDIA GST E-INVOICE` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para la India.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_india/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [🇮🇳 INDIA GST E-INVOICE](india-gst-e-invoice.md)
