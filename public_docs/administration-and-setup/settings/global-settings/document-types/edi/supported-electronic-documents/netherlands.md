---
description: "SI-UBL 2.0 tiene una entrada dedicada."
---

# Países Bajos

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para los Países Bajos, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de los Países Bajos.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

SI-UBL 2.0 tiene una entrada dedicada.

**Sintaxis:** UBL XML

Un archivo UBL no es automáticamente SI-UBL 2.0. Compruebe su identificador de personalización y la asignación nacional correspondiente.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `SI-UBL 2.0` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para los Países Bajos.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_netherlands/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [🇳🇱 SI-UBL 2.0](si-ubl-2-0.md)
