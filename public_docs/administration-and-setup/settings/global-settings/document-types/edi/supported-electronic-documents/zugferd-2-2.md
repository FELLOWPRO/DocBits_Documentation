---
description: Compatibilidad de DocBits con el documento electrónico ZUGFERD 2.2
---

# 🇩🇪 ZUGFERD 2.2

<!-- edocs-country-scope -->

{% hint style="info" %}
Consulte la guía del país para conocer los límites de versión, la configuración que se está utilizando y el vídeo explicativo del país: [Alemania](germany.md). La sintaxis, la versión de publicación y el perfil son opciones diferentes; una entrada del catálogo por sí sola no demuestra que se procese cada archivo o perfil.
{% endhint %}

| Propiedad                | Valor                       |
| ------------------------ | --------------------------- |
| **País / Región**        | Alemania                    |
| **Tipos de documento**   | Factura, Nota de crédito    |
| **Formato**              | CII (incrustado en PDF/A-3) |
| **Estándar**             | ZUGFeRD 2.2                 |
| **Basado en**            | EN 16931                    |

ZUGFeRD 2.2, publicado en 2022, se alinea con el estándar europeo EN 16931 y equivale a Factur-X 1.0.06. Utiliza la sintaxis XML CII D16B y admite cinco perfiles de conformidad: Minimum, Basic WL, Basic, EN 16931 (Comfort) y Extended.

## Configuración

DocBits ofrece entradas de Preview, Field Extraction y Transformation para ZUGFeRD 2.2 en **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc**. En [Configuración de ZUGFeRD](../zugferd/configuration.md) se explica cómo revisarlas o modificarlas. Estas entradas confirman la configuración disponible, no que se procese correctamente cada archivo o perfil. Pruebe facturas y notas de crédito representativas, los campos obligatorios y la exportación al ERP antes del uso productivo.

## Relacionado

* [Asignación de campos de ZUGFeRD 2.2](../zugferd/README.md)
* [Configuración de ZUGFeRD](../zugferd/configuration.md)
* [Documentos electrónicos compatibles](./)
