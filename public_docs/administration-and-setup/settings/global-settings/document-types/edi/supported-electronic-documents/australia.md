---
description: "PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Nueva Zelanda."
---

# Australia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Australia, qué versiones y sintaxis cubren las entradas y dónde encontrarlos en los ajustes. Indica qué comprobar antes de probar una factura electrónica entrante de Australia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

PINT A-NZ tiene entradas de reglas para facturas y notas de crédito compartidas con Nueva Zelanda.

**Sintaxis:** UBL XML

La etiqueta de familia activa no tiene un número fijo de publicación de PINT. Compruebe los identificadores de personalización y perfil; la entrega por red es una integración independiente.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo bajo el cual se busca la configuración. Una Transformation puede aun así clasificar una nota de crédito mediante un mapeo de Invoice, por lo que debe probar una nota de crédito y comprobar el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `PINT A-NZ` | Nota de crédito |
| `PINT A-NZ` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Australia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarados. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Invoice → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas la prueba y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Lo que significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

- [🇦🇺 AUNZ PINT](aunz-pint.md)
- [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
- [🇦🇺 PINT A-NZ](pint-a-nz.md)
