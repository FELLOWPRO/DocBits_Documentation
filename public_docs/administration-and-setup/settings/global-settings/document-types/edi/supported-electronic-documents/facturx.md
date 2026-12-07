---
description: Compatibilidad de DocBits con el documento electrónico FACTURX
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Antes de confiar en este formato.** El marcador XML 1p0 y Factur-X XMP Version 1.0 no identifican una versión de publicación. Mantenga la etiqueta genérica cuando se desconozca la publicación. Resumen del país: [Francia](france.md).
{% endhint %}

| Propiedad                | Valor                         |
| ------------------------ | ----------------------------- |
| **País / Región**        | Francia / Alemania            |
| **Tipos de documento**   | Factura, Nota de crédito      |
| **Formato**              | CII (incrustado en PDF/A-3)   |
| **Estándar**             | Factur-X                      |
| **Basado en**            | EN 16931                      |

Factur-X es el formato híbrido francés de factura electrónica, equivalente al ZUGFeRD alemán: un archivo PDF/A-3 con los datos de la factura incrustados como XML CII. Un CII Guideline ID armonizado puede identificar una familia y un perfil aunque varias publicaciones compartan el mismo marcador 1p0. Factur-X XMP Version 1.0 es un marcador de esquema, no una publicación como 1.08 o 1.09. El XMP de ZUGFeRD puede declarar su versión. Si no se dispone de metadatos de una fuente autorizada, mantenga el resultado de familia genérica y confirme el archivo original con el remitente.

## Versiones

| Versión | Qué es |
| --- | --- |
| Factur-X (genérico) | Úselo cuando no se pueda identificar la publicación a partir del archivo. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Publicaciones equivalentes, publicadas en 2020. La primera versión publicada conjuntamente, que estableció la interoperabilidad entre los ecosistemas de facturación electrónica francés y alemán. Perfiles: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Publicaciones equivalentes, publicadas en noviembre de 2024. Correcciones y actualizaciones de las reglas de negocio, validación Schematron mejorada y alineación con la especificación CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Publicaciones equivalentes. Tiene su propia página con la lista de perfiles y notas de prueba. |

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

| Componente                 | Estado        |
| -------------------------- | ------------- |
| Vista previa               | ✅ Compatible |
| Extracción de campos       | ✅ Compatible |
| Transformación             | ✅ Compatible |

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o de una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en marcha.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Vista previa de una factura Factur-X en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Factur-X de Francia</p></figcaption></figure>

## Relacionado

* [Francia](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [Configuración de ZUGFeRD](../zugferd/)
* [Documentos electrónicos compatibles](./)
