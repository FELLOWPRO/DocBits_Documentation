---
description: "ebInterface 4.3, 5.0, 6.0 y 6.1 tienen entradas independientes."
---

# Austria

Utilice esta guía para ver qué formatos de factura electrónica ha configurado DocBits para Austria, qué versiones y sintaxis cubren las entradas y dónde encontrarlos en los ajustes. Indica qué comprobar antes de probar una factura electrónica entrante de Austria.

[Todos los países y alcance de la compatibilidad](README.md)

## Variantes y límites de versión

ebInterface 4.3, 5.0, 6.0 y 6.1 tienen entradas independientes.

**Sintaxis:** XML

Haga coincidir el espacio de nombres XML con la versión configurada. Un espacio de nombres diferente puede requerir otra asignación.

## Formatos y componentes

Cada formato de la tabla tiene configurados los cuatro componentes (reconocimiento, Transformation, Preview y Extraction Paths). El tipo de documento es el tipo bajo el cual se busca la configuración. Una Transformation puede aun así clasificar una nota de crédito mediante un mapeo de Invoice, por lo que debe probar una nota de crédito y comprobar el tipo de documento almacenado.

| Formato | Tipo de documento |
| --- | --- |
| `EBINTERFACE 4.3` | Factura |
| `EBINTERFACE 5.0` | Factura |
| `EBINTERFACE 6.0` | Factura |
| `EBINTERFACE 6.1` | Factura |

## Recorrido en vídeo

Este breve vídeo recorre la selección del formato y la configuración para Austria.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/es.mp4" %}

## Compruebe un formato en su organización

Conserve el XML original (o el PDF con su XML incrustado) y lea de él la versión o el perfil declarados. Después abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Invoice → E-Doc** y busque la etiqueta de formato exacta de la tabla anterior. El procedimiento general, incluidas la prueba y la activación segura, se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion). Lo que significan los componentes se explica en [Cómo interpretar la matriz de compatibilidad](README.md#como-interpretar-la-matriz-de-compatibilidad).

## Referencia de formato relacionada

- [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)
