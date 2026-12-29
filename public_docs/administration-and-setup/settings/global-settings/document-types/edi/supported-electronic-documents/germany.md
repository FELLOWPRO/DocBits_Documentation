---
description: "XRechnung tiene trece versiones de 1.0 a 3.0.2, cada una en CII y UBL (26 etiquetas de versión y sintaxis), más entradas independientes de nota de crédito en CII para las tres últimas versiones. ZUGFeRD incluye perfiles antiguos y entradas 2.5 en CII y UBL."
---

# Alemania

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Alemania, qué versiones y sintaxis cubren las entradas y dónde encontrarlas en los ajustes. Le indica qué debe comprobar antes de probar una factura electrónica entrante de Alemania.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

XRechnung tiene trece etiquetas de versión de 1.0 a 3.0.2, cada una en CII y UBL. ZUGFeRD incluye perfiles antiguos y entradas 2.5 en CII y UBL.

**Sintaxis:** CII / UBL / PDF + XML

La sintaxis, la versión de publicación y el perfil son opciones diferentes. No deduzca una publicación de Factur-X a partir del marcador compartido 1p0.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede seguir clasificando una nota de crédito mediante una asignación de factura, así que pruebe una nota de crédito y compruebe el tipo de documento almacenado.

### XRechnung

XRechnung es el estándar alemán de facturas electrónicas dirigidas a organismos públicos y a sus proveedores. Se basa en EN 16931 y está disponible en dos sintaxis, **CII** y **UBL**. DocBits tiene una etiqueta de formato para cada una de las versiones siguientes en ambas sintaxis (26 etiquetas). Para las versiones 3.0, 3.0.1 y 3.0.2, el formato CII tiene además una entrada independiente para notas de crédito, por lo que el total es de 29 etiquetas.

| Versión | Qué es | CII | UBL | Nota de crédito CII | Nota práctica |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Versión inicial | Sí | Sí | - | Se mantiene para documentos antiguos. |
| 1.1 | Versión inicial | Sí | Sí | - | Se mantiene para documentos antiguos. |
| 1.2 | Versión inicial | Sí | Sí | - | Se mantiene para documentos antiguos. |
| 1.2.1 | Versión inicial | Sí | Sí | - | Se mantiene para documentos antiguos. |
| 1.2.2 | Versión inicial | Sí | Sí | - | Se mantiene para documentos antiguos. |
| 2.0 | Reestructuración importante con reglas de validación actualizadas | Sí | Sí | - | Generación anterior. |
| 2.0.1 | Versión de corrección de errores de la 2.0 | Sí | Sí | - | Generación anterior. |
| 2.1 | Reglas de validación Schematron mejoradas | Sí | Sí | - | Generación anterior. |
| 2.2 | Reglas de negocio adicionales | Sí | Sí | - | Generación anterior. |
| 2.3 | Alineación con Peppol | Sí | Sí | - | Generación anterior. |
| 3.0 | Generación actual, alineada con las últimas actualizaciones de EN 16931 | Sí | Sí | Sí | Úsela para documentos nuevos, salvo que su proveedor envíe una versión anterior. |
| 3.0.1 | Versión de mantenimiento de la 3.0 (correcciones, reglas de negocio actualizadas y validación Schematron) | Sí | Sí | Sí | Misma familia que la 3.0. |
| 3.0.2 | Versión de mantenimiento de la 3.0 (correcciones, reglas de negocio actualizadas y validación Schematron) | Sí | Sí | Sí | Misma familia que la 3.0. |

La versión que ha utilizado un proveedor se declara dentro del XML (identificador de personalización). Utilice la versión del archivo, no la que espera, para buscar la etiqueta de formato correspondiente. La etiqueta de formato que busca en Ajustes tiene la forma `XRECHNUNG <versión> <CII o UBL>`, por ejemplo `XRECHNUNG 3.0.2 UBL`.

La asignación de campos y la configuración se describen en la [vista general de XRechnung](../xrechnung/README.md) y en [Asignación de campos de XRechnung](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Vistas previas predeterminadas

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Vista previa predeterminada de DocBits de una factura XRechnung en sintaxis CII"><figcaption><p>Vista previa predeterminada de DocBits de una factura XRechnung CII (el diseño de la vista previa es el mismo para todas las versiones).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Vista previa predeterminada de DocBits de una factura XRechnung en sintaxis UBL"><figcaption><p>Vista previa predeterminada de DocBits de una factura XRechnung UBL (el diseño de la vista previa es el mismo para todas las versiones).</p></figcaption></figure>

### Documentos de pedido de XRechnung

| Formato | Tipo de documento |
| --- | --- |
| `XRECHNUNG ORDER` | Pedido |
| `XRECHNUNG ORDER RESPONSE` | Confirmación de pedido |

### ZUGFeRD y otros

| Formato | Tipo de documento |
| --- | --- |
| `EDNA UTILITY CII` | Factura |
| `ZUGFERD 1.0 BASIC` | Factura |
| `ZUGFERD 1.0 COMFORT` | Factura |
| `ZUGFERD 1.0 EXTENDED` | Factura |
| `ZUGFERD 2.2` | Factura |
| `ZUGFERD 2.3.2` | Factura |
| `ZUGFERD 2.4` | Factura |
| `ZUGFERD 2.5 CII` | Factura |
| `ZUGFERD 2.5 UBL` | Factura |

<details>

<summary>Etiquetas de configuración adicionales</summary>

Estas etiquetas tienen entradas de configuración, pero no una regla de reconocimiento independiente. Una familia genérica o una identificación más precisa pueden permitir seleccionar una ruta compatible. Su presencia por sí sola no demuestra la detección automática de esa publicación o perfil.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

Para las reglas sobre los números de versión de Factur-X y ZUGFeRD, consulte [Factur-X / ZUGFeRD: no deduzca una versión de publicación sin pruebas](README.md#factur-x--zugferd-no-deduzca-una-version-de-publicacion-sin-pruebas).

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Alemania.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarado. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

<details>

<summary>Páginas de detalle de cada formato</summary>

* [🇩🇪 XRECHNUNG, todas las versiones de la 1.0 a la 3.0.2 (CII y UBL)](germany.md#xrechnung)
* [Vista general y configuración de ZUGFeRD](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
