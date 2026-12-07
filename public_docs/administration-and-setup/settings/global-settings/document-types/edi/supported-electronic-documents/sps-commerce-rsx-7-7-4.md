---
description: Compatibilidad de DocBits con el documento electrónico SPS COMMERCE RSX 7.7.4
---

# SPS COMMERCE RSX 7.7.4

<!-- edocs-country-scope -->

Utilice esta página cuando los socios comerciales envíen transacciones del comercio minorista como archivos SPS Commerce RSX (Retail Standard XML). DocBits lee el XML y lo utiliza para la vista previa y los campos del documento.

{% hint style="info" %}
SPS Commerce RSX es un formato XML del comercio minorista, no un formato Peppol. El procesamiento de archivos no proporciona por sí mismo conectividad con socios comerciales.
{% endhint %}

| Propiedad | Valor |
|----------|-------|
| **País / Región** | Internacional (principalmente Norteamérica) |
| **Tipos de documento** | Factura (810), Orden de compra (850), ASN (856) |
| **Formato** | XML |
| **Estándar** | SPS Commerce RSX 7.7.4 (Retail Standard XML) |

SPS Commerce RSX (Retail Standard XML) 7.7.4 es un estándar de traducción de EDI a XML utilizado en la cadena de suministro del comercio minorista. Proporciona representaciones XML de las transacciones EDI más habituales, como facturas (810), órdenes de compra (850) y avisos de envío anticipado (856).

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `SPS COMMERCE RSX 7.7.4`). Factura, orden de compra, aviso de envío anticipado, confirmación de orden de compra y cambio de orden de compra tienen cada uno su propia entrada de regla con clasificación, transformación, vista previa y rutas de extracción. La [guía Internacional](international.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Relacionado

- [Documentos electrónicos compatibles](./)
* [Guía Internacional](international.md)
