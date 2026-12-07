---
description: Compatibilidad de DocBits con el documento electrónico INDONESIA E-FAKTUR
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Antes de confiar en este formato.** La entrada no indica un número de publicación. Confirme el contenido XML real. Una factura impresa o una imagen QR no demuestra la compatibilidad con XML. Resumen del país: [Indonesia](indonesia.md).
{% endhint %}

| Propiedad              | Valor                                      |
| ---------------------- | ------------------------------------------ |
| **País / Región**      | Indonesia                                  |
| **Tipos de documento** | Factura fiscal (Faktur Pajak)              |
| **Formato**            | XML/CSV                                    |
| **Estándar**           | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur es el sistema indonesio de facturas fiscales electrónicas gestionado por la Dirección General de Impuestos (DJP). Es obligatorio para todos los contribuyentes PKP (Pengusaha Kena Pajak) e incluye el número de serie NSFP (Nomor Seri Faktur Pajak), los identificadores fiscales NPWP y los cálculos de PPN (IVA).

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Vista previa de la factura Indonesia E-Faktur en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Indonesia E-Faktur</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
