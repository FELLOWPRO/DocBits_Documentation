---
description: Compatibilidad de DocBits con el documento electrónico FATTURAPA
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Antes de confiar en este formato.** La etiqueta de familia no certifica todas las publicaciones de FatturaPA ni la transmisión por SDI. Compruebe el esquema de origen y los requisitos del receptor. Resumen del país: [Italia](italy.md).
{% endhint %}

| Propiedad              | Valor                                    |
| ---------------------- | ---------------------------------------- |
| **País / Región**      | Italia                                   |
| **Tipos de documento** | Factura, Nota de crédito, Factura simplificada |
| **Formato**            | XML (FatturaPA 1.2.x)                    |
| **Estándar**           | FatturaPA (SDI)                          |

FatturaPA es el estándar italiano de facturación electrónica impuesto por la Agenzia delle Entrate. Desde enero de 2019, todas las facturas entre empresas italianas deben transmitirse a través del Sistema di Interscambio (SDI). DocBits procesa los documentos XML de FatturaPA y extrae todos los campos de cabecera y de línea.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

| Componente             | Estado          |
| ---------------------- | --------------- |
| Vista previa           | ✅ Compatible    |
| Extracción de campos   | ✅ Compatible    |
| Transformación         | ✅ Compatible    |

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o de una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en marcha.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Vista previa de la factura FatturaPA en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura FatturaPA de Italia</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
