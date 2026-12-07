---
description: FACTURX 1.09 - ZUGFERD 2.5 — Compatibilidad con documentos electrónicos en DocBits
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Antes de confiar en este formato.** El marcador XML 1p0 y Factur-X XMP Version 1.0 no identifican una versión de publicación. Mantenga la etiqueta genérica cuando se desconozca la publicación. Resumen del país: [Francia](france.md).
{% endhint %}

| Propiedad | Valor |
|-----------|-------|
| **País / Región** | Francia / Alemania |
| **Tipos de documento** | Factura, Nota de crédito (compruebe la asignación efectiva) |
| **Formato** | CII (PDF/A-3 incrustado) |
| **Estándar** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Basado en** | EN 16931 |

ZUGFeRD 2.5 y Factur-X 1.09 son publicaciones equivalentes. El formato híbrido incorpora XML CII D22B en PDF/A-3; UBL no es su sintaxis XML. Consulte la [referencia de publicación de FeRD](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

El estándar define los perfiles MINIMUM, BASIC WL, BASIC, EN16931 y EXTENDED. Un nombre de perfil en el catálogo no demuestra su detección automática ni la cobertura completa de campos. MINIMUM y BASIC WL pueden omitir información de las líneas que su integración necesita.

Existe una [publicación posterior, Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/), que debe identificarse por separado; el identificador de familia `1p0` por sí solo no basta.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

DocBits tiene una configuración para `FACTURX 1.09 - ZUGFERD 2.5` para facturas:

| Componente | Configuración |
|------------|---------------|
| Vista previa | `PREVIEW` (XSLT) |
| Extracción de campos | `EXTRACTION_PATHS` (JSON) |
| Transformación | `TRANSFORMATION` (XSLT) |

Estas entradas confirman la configuración disponible, no el procesamiento correcto de cada archivo o perfil. Compruebe el origen predeterminado o personalizado y la versión activa en su organización. La compatibilidad del estándar con versiones anteriores no garantiza resultados de extracción o transformación sin cambios. Pruebe por separado facturas y notas de crédito representativas, los campos necesarios y la exportación al ERP; la validación legal y los requisitos de la red de transmisión necesitan su propia aceptación.

## Relacionados

* [ZUGFeRD 2.5](zugferd-2-5.md)
* [Configuración de ZUGFeRD](../zugferd/configuration.md)
* [Mapeo de campos de ZUGFeRD](../zugferd/)
* [Documentos electrónicos compatibles](./)
