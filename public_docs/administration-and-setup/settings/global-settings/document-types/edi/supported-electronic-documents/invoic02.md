---
description: Compatibilidad de DocBits con el documento electrónico INVOIC02
---

# INVOIC02

{% hint style="info" %}
**Antes de confiar en este formato.** Esta página trata solo el mensaje INVOIC (factura). Los mensajes de pedido, de respuesta y de aviso de expedición utilizan asignaciones diferentes. DocBits lee el archivo; no proporciona un punto de acceso Peppol ni una conexión con socios comerciales. Resumen del país: [Internacional](international.md).
{% endhint %}

| Propiedad              | Valor                   |
| ---------------------- | ----------------------- |
| **País / Región**      | Internacional           |
| **Tipos de documento** | Factura                 |
| **Formato**            | EDIFACT                 |
| **Estándar**           | UN/EDIFACT INVOIC D.02B |

INVOIC02 es un mensaje de factura UN/EDIFACT basado en la versión de directorio D.02B. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) es un estándar EDI muy utilizado en logística, comercio minorista y fabricación. DocBits analiza la estructura de segmentos de EDIFACT y extrae los campos de cabecera, de línea y de resumen.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Vista previa de la factura INVOIC02 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura INVOIC02</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
