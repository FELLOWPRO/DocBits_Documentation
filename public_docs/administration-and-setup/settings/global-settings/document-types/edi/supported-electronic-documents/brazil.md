---
description: "Brasil tiene entradas NF-e, NFC-e, CT-e, NFS-e y SPED NFS-e. NFS-e incluye las versiones 1.00 y de 2.00 a 2.04; SPED incluye 1.00.02 y 1.01."
---

# Brasil

Esta página enumera los formatos de documento electrónico de Brasil que DocBits tiene configurados, las etiquetas de formato exactas que debe buscar en Ajustes y qué componentes de configuración existen para cada uno. En la [vista general](README.md#compruebe-un-formato-en-su-organizacion) se describe cómo comprobar y probar un formato.

[Todos los países y alcance de la compatibilidad](README.md)

## Vídeo explicativo del país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/es.mp4" %}

[Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/es.vtt)

## Variantes y límites de versión

Brasil tiene entradas NF-e, NFC-e, CT-e, NFS-e y SPED NFS-e. NFS-e incluye las versiones 1.00 y de 2.00 a 2.04; SPED incluye 1.00.02 y 1.01.

**Sintaxis:** XML

Son familias de documentos diferentes: NF-e (bienes y comercio interestatal), NFC-e, CT-e y NFS-e (facturas de servicios). Una versión NFS-e configurada no certifica todos los esquemas municipales ni todos los diseños nacionales de facturas de servicios.

Las tablas reflejan una comprobación de la configuración de octubre de 2026. Enumeran las reglas y los componentes de configuración disponibles; no certifican todos los archivos, los requisitos legales ni el despliegue en producción. Consulte [cómo leer la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Matriz de reglas y componentes inspeccionados

| Etiqueta de formato exacta | Tipo de documento | Componentes disponibles (C / T / P / E) |
| --- | --- | --- |
| `BRAZIL CT-E` | `INVOICE` | C / T / P / E |
| `BRAZIL NF-E` | `INVOICE` | C / T / P / E |
| `BRAZIL NF-E (Import)` | `INVOICE` | C / T / P / E |
| `BRAZIL NFC-E` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 1.00` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 2.00` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 2.01` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 2.02` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 2.03` | `INVOICE` | C / T / P / E |
| `BRAZIL NFS-E 2.04` | `INVOICE` | C / T / P / E |
| `BRAZIL SPED NFS-E 1.00.02` | `INVOICE` | C / T / P / E |
| `BRAZIL SPED NFS-E 1.01` | `INVOICE` | C / T / P / E |

C = clasificación, T = Transformation, P = Preview, E = Extraction Paths. Un guion significa que no se informó de ningún componente propio para este formato y tipo de documento. Detalles: [lea la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Encuentre la asignación en DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-brazil-es.png" alt="Lista de E-Doc en Ajustes con BRAZIL NFS-E y sus componentes de configuración"><figcaption><p>El formato representativo en la lista de E-Doc con sus componentes de configuración. Las demás versiones figuran en la matriz.</p></figcaption></figure>

## Pruebe antes de la puesta en marcha

Pruebe un archivo de origen representativo antes de confiar en un formato, como se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion) y en las [pruebas de aceptación](../credit-note-recognized-as-invoice.md).

## Referencia de formato relacionada

- [🇧🇷 BRAZIL NF-E](brazil-nfe.md)
- [🇧🇷 BRAZIL NFC-E](brazil-nfce.md)
- [🇧🇷 BRAZIL CT-E](brazil-cte.md)
- [🇧🇷 BRAZIL NFS-E](brazil-nfse.md)
