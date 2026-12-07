---
description: "KSeF tiene entradas genéricas, FA2 y FA3."
---

# Polonia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Polonia, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Polonia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

KSeF tiene entradas genéricas, FA2 y FA3.

**Sintaxis:** XML

FA2 y FA3 utilizan estructuras diferentes. Confirme el esquema de origen y pruebe la asignación adecuada. Analizar el archivo no envía una factura a KSeF.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `KSEF` | Factura |
| `KSEF FA2` | Factura |
| `KSEF FA3` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Polonia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_poland/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [🇵🇱 KSEF](ksef.md)
