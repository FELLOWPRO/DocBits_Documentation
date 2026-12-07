---
description: "e-SLOG 1.6 y 2.0 tienen entradas independientes."
---

# Eslovenia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Eslovenia, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Eslovenia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

e-SLOG 1.6 y 2.0 tienen entradas independientes.

**Sintaxis:** XML

Las dos versiones tienen estructuras XML diferentes. Utilice el esquema de origen para elegir, en lugar de seleccionar una regla por el nombre del archivo.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `E-SLOG 1.6` | Factura |
| `E-SLOG 2.0` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Eslovenia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_slovenia/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [eSLOG 1.6 y 2.0](../eslog-1.6-and-2.0.md)
