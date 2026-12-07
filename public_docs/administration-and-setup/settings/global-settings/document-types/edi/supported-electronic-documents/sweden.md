---
description: "Svefaktura 1.0 es la entrada sueca identificada por nombre."
---

# Suecia

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Suecia, qué versiones y sintaxis abarcan las entradas y dónde encontrarlas en la configuración. Indica qué debe comprobar antes de probar una factura electrónica entrante de Suecia.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

Svefaktura 1.0 es la entrada sueca identificada por nombre.

**Sintaxis:** XML

Distinga esta familia antigua de Peppol BIS Billing 3.0. Compruebe qué perfil espera el destinatario.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo con el que se busca la configuración. Una Transformation puede clasificar igualmente una nota de crédito mediante una asignación de factura, por lo que debe probar una nota de crédito y comprobar el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `SVEFAKTURA 1.0` | Factura |

## Recorrido en vídeo

Este breve vídeo muestra la selección del formato y la configuración para Suecia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y consulte en él la versión o el perfil declarados. A continuación, abra **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas las pruebas y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organización). Qué significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#cómo-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

- [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)
