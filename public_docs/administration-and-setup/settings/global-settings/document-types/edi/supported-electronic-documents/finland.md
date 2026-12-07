---
description: "Finvoice 1.3, 2.0, 2.01 y 3.0 tienen entradas independientes. TEAPPSXML es otra familia."
---

# Finlandia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Finlandia, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Finlandia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

Finvoice 1.3, 2.0, 2.01 y 3.0 tienen entradas independientes. TEAPPSXML es otra familia.

**Sintaxis:** XML

Compruebe la versión del archivo de origen antes de elegir una asignación. La etiqueta TEAPPSXML no indica una versión de publicación.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `FINVOICE 1.3` | Factura |
| `FINVOICE 2.0` | Factura |
| `FINVOICE 2.01` | Factura |
| `FINVOICE 3.0` | Factura |
| `TEAPPSXML` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Finlandia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_finland/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [🇫🇮 FINVOICE](finvoice.md)
* [🇫🇮 TEAPPSXML](teappsxml.md)
