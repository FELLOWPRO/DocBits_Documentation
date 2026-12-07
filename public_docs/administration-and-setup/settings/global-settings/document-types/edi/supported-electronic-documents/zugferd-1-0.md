---
description: Compatibilidad de DocBits con el documento electrónico ZUGFeRD 1.0 (Basic, Comfort, Extended)
---

# 🇩🇪 ZUGFERD 1.0

<!-- edocs-country-scope -->

{% hint style="info" %}
Consulte la guía del país para conocer los límites de versión, la configuración que se está utilizando y el vídeo explicativo del país: [Alemania](germany.md). La sintaxis, la versión de publicación y el perfil son opciones diferentes; una entrada del catálogo por sí sola no demuestra que se procese cada archivo o perfil.
{% endhint %}

| Propiedad                | Valor                              |
| ------------------------ | ---------------------------------- |
| **País / Región**        | Alemania                           |
| **Tipos de documento**   | Factura, Nota de crédito           |
| **Formato**              | CII (incrustado en PDF/A-3)        |
| **Estándar**             | ZUGFeRD 1.0                        |
| **Perfiles**             | Basic, Comfort, Extended           |
| **Basado en**            | Especificación ZUGFeRD 1.0         |

ZUGFeRD 1.0 fue el estándar híbrido alemán de facturación original, publicado en 2014. Incrusta un archivo XML CII (ZUGFeRD-invoice.xml) dentro de un documento PDF/A-3. Esta versión es anterior a la norma europea EN 16931 y utiliza su propio sistema de perfiles. DocBits utiliza una única configuración de ZUGFeRD 1.0 para los tres perfiles.

## Perfiles

| Perfil | Qué aporta |
| --- | --- |
| Basic | Datos esenciales de la factura: número, fecha, vendedor y comprador, líneas e importes de impuestos. |
| Comfort | Amplía Basic con campos adicionales, como condiciones de pago, información de entrega y desgloses fiscales detallados. |
| Extended | El perfil más completo; añade extensiones específicas del sector a Basic y Comfort. |

Cuanto más completo es el perfil, más campos puede rellenar DocBits automáticamente. Los campos que un perfil no contiene quedan vacíos y deben completarse manualmente o mediante reglas.

## Configuración

DocBits ofrece entradas de Preview, Field Extraction y Transformation para ZUGFeRD 1.0 en **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc**. En [Configuración de ZUGFeRD](../zugferd/configuration.md) se explica cómo revisarlas o modificarlas. Estas entradas confirman la configuración disponible, no que se procese correctamente cada archivo o perfil. Pruebe facturas y notas de crédito representativas, los campos obligatorios y la exportación al ERP antes del uso productivo.

## Relacionado

* [Asignación de campos de ZUGFeRD 1.0](../zugferd/README.md)
* [Configuración de ZUGFeRD](../zugferd/configuration.md)
* [Documentos electrónicos compatibles](./)
