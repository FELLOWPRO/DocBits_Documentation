---
description: "JP PINT y JP PINT Self-Billing son entradas independientes."
---

# Japón

Esta página enumera los formatos de documento electrónico de Japón que DocBits tiene configurados, las etiquetas de formato exactas que debe buscar en Ajustes y qué componentes de configuración existen para cada uno. En la [vista general](README.md#compruebe-un-formato-en-su-organizacion) se describe cómo comprobar y probar un formato.

[Todos los países y alcance de la compatibilidad](README.md)

## Vídeo explicativo del país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_japan/v2/es.mp4" %}

[Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_japan/v2/es.vtt)

## Variantes y límites de versión

JP PINT y JP PINT Self-Billing son entradas independientes.

**Sintaxis:** UBL XML

La autofacturación es una variante del proceso de negocio, no una elección de idioma. Compruebe el identificador de personalización y la variante configurada.

Las tablas reflejan una comprobación de la configuración de octubre de 2026. Enumeran las reglas y los componentes de configuración disponibles; no certifican todos los archivos, los requisitos legales ni el despliegue en producción. Consulte [cómo leer la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Matriz de reglas y componentes inspeccionados

| Etiqueta de formato exacta | Tipo de documento | Componentes disponibles (C / T / P / E) |
| --- | --- | --- |
| `JP PINT` | `INVOICE` | C / T / P / E |
| `JP PINT SELF-BILLING` | `INVOICE` | C / T / P / E |

C = clasificación, T = Transformation, P = Preview, E = Extraction Paths. Un guion significa que no se informó de ningún componente propio para este formato y tipo de documento. Detalles: [lea la matriz de componentes](README.md#lea-la-matriz-de-componentes-de-las-paginas-por-pais).

## Encuentre la asignación en DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-japan-es.png" alt="Lista de E-Doc en Ajustes con JP PINT y sus componentes de configuración"><figcaption><p>El formato representativo en la lista de E-Doc con sus componentes de configuración. Las demás versiones figuran en la matriz.</p></figcaption></figure>

## Pruebe antes de la puesta en marcha

Pruebe un archivo de origen representativo antes de confiar en un formato, como se describe en [Compruebe un formato en su organización](README.md#compruebe-un-formato-en-su-organizacion) y en las [pruebas de aceptación](../credit-note-recognized-as-invoice.md).

## Referencia de formato relacionada

- [🇯🇵 JP PINT](jp-pint.md)
