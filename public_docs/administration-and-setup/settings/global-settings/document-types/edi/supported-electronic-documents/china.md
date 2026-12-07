---
description: "El catálogo incluye Fapiao, E-Fapiao, General VAT Invoice y Special VAT Invoice."
---

# China

Esta página enumera los formatos de documento electrónico de China que DocBits tiene configurados, las etiquetas de formato exactas que debe buscar en Ajustes y qué componentes de configuración existen para cada uno. En la [vista general](README.md#compruebe-un-formato-en-su-organizacion) se describe cómo comprobar y probar un formato.

[Todos los países y alcance de la compatibilidad](README.md)

## Vídeo explicativo del país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/es.mp4" %}

[Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/es.vtt)

## Variantes y límites de versión

El catálogo incluye Fapiao, E-Fapiao, General VAT Invoice y Special VAT Invoice.

**Sintaxis:** XML

El adaptador documentado utiliza el espacio de nombres XML urn:china:tax:fapiao:1.0. No dé por hecho que todos los archivos OFD nativos, PDF o exportaciones de la plataforma fiscal cumplen ese contrato.

Las tablas reflejan una comprobación de la configuración de octubre de 2026. Enumeran las reglas y los componentes de configuración disponibles; no certifican todos los archivos, los requisitos legales ni el despliegue en producción. Consulte [cómo leer la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Matriz de reglas y componentes inspeccionados

| Etiqueta de formato exacta | Tipo de documento | Componentes disponibles (C / T / P / E) |
| --- | --- | --- |
| `CHINA E-FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA GENERAL VAT INVOICE` | `INVOICE` | C / T / P / E |
| `CHINA SPECIAL VAT INVOICE` | `INVOICE` | C / T / P / E |

C = clasificación, T = Transformation, P = Preview, E = Extraction Paths. Un guion significa que no se informó de ningún componente propio para este formato y tipo de documento. Detalles: [lea la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Encuentre la asignación en DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-china-es.png" alt="Lista de E-Doc en Ajustes con CHINA GENERAL VAT INVOICE y sus componentes de configuración"><figcaption><p>El formato representativo en la lista de E-Doc con sus componentes de configuración. Las demás versiones figuran en la matriz.</p></figcaption></figure>

## Pruebe antes de la puesta en marcha

Pruebe un archivo de origen representativo antes de confiar en un formato, como se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion) y en las [pruebas de aceptación](../credit-note-recognized-as-invoice.md).

## Referencia de formato relacionada

- [🇨🇳 China Fapiao](china-fapiao.md)
