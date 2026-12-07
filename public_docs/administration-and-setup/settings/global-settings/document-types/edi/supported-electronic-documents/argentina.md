---
description: "Argentina AFIP y Factura Electronica son etiquetas configuradas."
---

# Argentina

Esta página enumera los formatos de documento electrónico de Argentina que DocBits tiene configurados, las etiquetas exactas de formato que debe buscar en Ajustes y qué componentes de configuración existen para cada uno. Cómo comprobar y probar un formato se describe en la [descripción general](README.md#compruebe-un-formato-en-su-organizacion).

[Todos los países y alcance de la compatibilidad](README.md)

## Explicación del país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/es.mp4" %}

[Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/es.vtt)

## Variantes y límites de versión

Argentina AFIP y Factura Electronica son etiquetas configuradas.

**Sintaxis:** XML

La entrada de clasificación de notas de crédito no tiene un paquete de extracción dedicado en el estado inspeccionado. Verifique la asignación utilizada y pruebe un ejemplo real de nota de crédito.

Las tablas reflejan una comprobación de la configuración de octubre de 2026. Enumeran las reglas y los componentes de configuración disponibles, no una certificación de todos los archivos, requisitos legales o despliegues en producción. Consulte [cómo leer la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Matriz de reglas y componentes inspeccionados

| Etiqueta de formato exacta | Tipo de documento | Componentes disponibles (C / T / P / E) |
| --- | --- | --- |
| `ARGENTINA AFIP` | `CREDIT_NOTE` | C / — / — / — |
| `ARGENTINA AFIP` | `INVOICE` | C / T / P / E |
| `ARGENTINA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = clasificación, T = Transformation, P = Preview, E = Extraction Paths. Un guion significa que no se informó de ningún componente propio para este formato y tipo de documento. Detalles: [cómo leer la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Encuentre la asignación en DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-argentina-es.png" alt="Lista de E-Doc en Ajustes con ARGENTINA AFIP y sus componentes de configuración"><figcaption><p>El formato representativo en la lista de E-Doc con sus componentes de configuración. Las demás versiones figuran en la matriz.</p></figcaption></figure>

## Pruebe antes de la implantación

Pruebe un archivo de origen representativo antes de confiar en un formato, como se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion) y en [Pruebas de aceptación](README.md#compruebe-un-formato-en-su-organizacion).

## Referencia de formato relacionada

- [🇦🇷 ARGENTINA AFIP](argentina-afip.md)
- [🇦🇷 ARGENTINA FACTURA ELECTRONICA](argentina-factura-electronica.md)
