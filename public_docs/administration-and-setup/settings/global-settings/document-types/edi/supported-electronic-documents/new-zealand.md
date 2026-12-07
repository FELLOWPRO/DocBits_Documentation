---
description: "PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Australia."
---

# Nueva Zelanda

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Nueva Zelanda, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Nueva Zelanda.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Australia.

**Sintaxis:** UBL XML

La etiqueta de familia activa no tiene un número fijo de publicación de PINT. Compruebe los identificadores de personalización y perfil. La entrega por red es una integración independiente.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `PINT A-NZ` | Nota de crédito |
| `PINT A-NZ` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Nueva Zelanda.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_new_zealand/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).
