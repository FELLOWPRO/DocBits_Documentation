---
description: Compatibilidad de DocBits con el documento electrónico ZUGFERD 2.3
---

# 🇩🇪 ZUGFERD 2.3

<!-- edocs-country-scope -->

{% hint style="info" %}
Consulte la guía del país para conocer los límites de versión, la configuración que se está utilizando y el vídeo explicativo del país: [Alemania](germany.md). La sintaxis, la versión de publicación y el perfil son opciones diferentes; una entrada del catálogo por sí sola no demuestra que se procese cada archivo o perfil.
{% endhint %}

| Propiedad                | Valor                       |
| ------------------------ | --------------------------- |
| **País / Región**        | Alemania                    |
| **Tipos de documento**   | Factura, Nota de crédito    |
| **Formato**              | CII (incrustado en PDF/A-3) |
| **Estándar**             | ZUGFeRD 2.3                 |
| **Basado en**            | EN 16931                    |

ZUGFeRD 2.3, publicado en septiembre de 2024, equivale a Factur-X 1.0.07. Actualiza el XML CII a la especificación D22B, añade reglas de validación mejoradas e incorpora compatibilidad con el perfil de referencia XRechnung para cumplir los requisitos alemanes B2G.

## Configuración

DocBits ofrece entradas de Preview, Field Extraction y Transformation para ZUGFeRD 2.3 en **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc**. En [Configuración de ZUGFeRD](../zugferd/configuration.md) se explica cómo revisarlas o modificarlas. Estas entradas confirman la configuración disponible, no que se procese correctamente cada archivo o perfil. Pruebe facturas y notas de crédito representativas, los campos obligatorios y la exportación al ERP antes del uso productivo.

## Relacionado

* [Asignación de campos de ZUGFeRD 2.3](../zugferd/README.md)
* [Configuración de ZUGFeRD](../zugferd/configuration.md)
* [Documentos electrónicos compatibles](./)
