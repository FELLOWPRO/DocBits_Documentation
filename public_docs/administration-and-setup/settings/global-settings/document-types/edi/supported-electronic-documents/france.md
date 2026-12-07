---
description: "Factur-X tiene entradas genéricas y específicas de publicación, incluidas 1.0.05, 1.08 y 1.09. VRBL FR CIUS 1.0 es independiente."
---

# Francia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Francia, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Francia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

Factur-X tiene entradas genéricas y específicas de publicación, incluidas 1.0.05, 1.08 y 1.09. VRBL FR CIUS 1.0 es independiente.

**Sintaxis:** CII / PDF + XML

El marcador XML 1p0 y Factur-X XMP Version 1.0 no identifican una versión de publicación. Mantenga la etiqueta genérica cuando se desconozca la publicación.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `FACTURX` | Factura |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Factura |
| `FACTURX 1.0.05 BASIC` | Factura |
| `FACTURX 1.0.05 EN16931` | Factura |
| `FACTURX 1.0.05 EXTENDED` | Factura |
| `FACTURX 1.08 - ZUGFERD 2.4` | Factura |
| `FACTURX 1.09 - ZUGFERD 2.5` | Factura |
| `VRBL FR CIUS 1.0` | Factura |

<details>

<summary>Etiquetas de configuración adicionales</summary>

Estas etiquetas tienen entradas de configuración, pero no una regla de reconocimiento independiente. Una familia genérica o una identificación más precisa pueden permitir seleccionar una ruta compatible. Su presencia por sí sola no demuestra la detección automática de esa publicación o perfil.

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

Para las reglas sobre los números de versión de Factur-X y ZUGFeRD, consulte [Factur-X / ZUGFeRD: no deduzca una versión de publicación sin pruebas](README.md#factur-x--zugferd-no-deduzca-una-version-de-publicacion-sin-pruebas).

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Francia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)
