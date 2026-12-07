---
description: Compatibilidad de DocBits con el documento electrónico KOREA E-TAX INVOICE
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Antes de confiar en este formato.** Las etiquetas no indican una publicación. Haga coincidir la estructura XML real y no considere la extracción una prueba de aceptación por la plataforma fiscal. Resumen del país: [Corea del Sur](korea.md).
{% endhint %}

| Propiedad              | Valor                              |
| ---------------------- | ---------------------------------- |
| **País / Región**      | Corea del Sur                      |
| **Tipos de documento** | Factura fiscal                     |
| **Formato**            | XML                                |
| **Estándar**           | Korean E-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice es el estándar de factura fiscal electrónica gestionado por el Servicio Nacional de Impuestos (NTS) a través del sistema HomeTax. Las empresas deben emitir facturas fiscales electrónicas en las operaciones B2B y transmitirlas al NTS. El formato incluye el número de registro mercantil, el desglose del importe de impuestos y el número de aprobación del NTS.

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

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Vista previa de Korea e-Tax Invoice en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una Korea e-Tax Invoice</p></figcaption></figure>

## Relacionado

* [Korea NTS](korea-nts.md) (familia más amplia de documentos NTS, incluidos los recibos de efectivo)
* [Documentos electrónicos compatibles](./)
