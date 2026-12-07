---
description: "Uruguay CFE tiene entradas genéricas, 24 y 25. También figuran E-Factura y E-Nota Credito."
---

# Uruguay

Esta página enumera los formatos de documento electrónico de Uruguay que DocBits tiene configurados, las etiquetas de formato exactas que debe buscar en Configuración y los componentes de configuración disponibles para cada uno. En la [descripción general](README.md#compruebe-un-formato-en-su-organización) se explica cómo comprobar y probar un formato.

[Todos los países y alcance de la compatibilidad](README.md)

## Vídeo explicativo del país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/es.mp4" %}

[Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/es.vtt)

## Variantes y límites de versión

Uruguay CFE tiene entradas genéricas, 24 y 25. También figuran E-Factura y E-Nota Credito.

**Sintaxis:** XML

Las entradas de notas de crédito carecen de paquetes de extracción dedicados en el estado inspeccionado. Confirme la versión CFE y la asignación de factura o nota de crédito utilizada.

Las tablas reflejan una comprobación de la configuración realizada en octubre de 2026. Enumeran las reglas y los componentes de configuración disponibles; no certifican todos los archivos, los requisitos legales ni el despliegue en producción. Consulte [cómo interpretar la matriz de componentes](README.md#cómo-interpretar-la-matriz-de-componentes-en-las-páginas-de-país).

## Matriz de reglas y componentes inspeccionados

| Etiqueta de formato exacta | Tipo de documento | Componentes disponibles (C / T / P / E) |
| --- | --- | --- |
| `URUGUAY E-FACTURA` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY CFE` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 24` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 25` | `INVOICE` | C / T / P / E |
| `URUGUAY E-FACTURA` | `INVOICE` | C / T / P / E |

C = clasificación, T = Transformation, P = Preview, E = Extraction Paths. Un guion indica que no se informó de ningún componente dedicado para este formato y tipo de documento. Detalles: [interpretar la matriz de componentes](README.md#cómo-interpretar-la-matriz-de-componentes-en-las-páginas-de-país).

## Encuentre la asignación en DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-es.png" alt="Lista E-Doc en Configuración con URUGUAY CFE 25 y sus componentes de configuración"><figcaption><p>El formato representativo en la lista E-Doc con sus componentes de configuración. Las demás versiones figuran en la matriz.</p></figcaption></figure>

## Pruebas antes del despliegue

Pruebe un archivo de origen representativo antes de confiar en un formato, tal como se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organización) y en [Pruebas de aceptación](../credit-note-recognized-as-invoice.md).

## Referencia de formato relacionada

- [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
- [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)
