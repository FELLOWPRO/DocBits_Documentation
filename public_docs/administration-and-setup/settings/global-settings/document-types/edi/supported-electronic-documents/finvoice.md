---
description: Compatibilidad de DocBits con el documento electrónico Finvoice (1.3, 2.0, 2.01 y 3.0)
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Antes de confiar en este formato.** Compruebe la versión del origen antes de elegir una asignación. La etiqueta TEAPPSXML no indica una publicación. Resumen del país: [Finlandia](finland.md).
{% endhint %}

| Propiedad | Valor |
| --------- | ----- |
| **País / Región** | Finlandia |
| **Tipos de documento** | Factura, Nota de crédito (según la versión) |
| **Formato** | XML (envoltorio SOAP hasta la versión 2.01) |
| **Estándar** | Finvoice 1.3, 2.0, 2.01, 3.0 |

Finvoice es el estándar finlandés de facturación electrónica mantenido por Finance Finland. Define un formato XML estructurado para la facturación entre los bancos finlandeses y sus clientes empresariales. DocBits admite cuatro versiones. Comparten una misma vista previa y el mismo conjunto de componentes, por lo que se describen en esta página.

## Versiones

| Versión | Qué es | Tipos de documento | Formato |
| --- | --- | --- | --- |
| Finvoice 1.3 | Una versión anterior. Utiliza un envoltorio de mensaje SOAP. | Factura | XML (envoltorio SOAP) |
| Finvoice 2.0 | Mejor soporte de las condiciones de pago, los datos de entrega y la declaración del IVA de la UE. Mantiene el modelo de transporte basado en SOAP que se utiliza en las redes bancarias finlandesas. | Factura, Nota de crédito | XML (envoltorio SOAP) |
| Finvoice 2.01 | Una versión de mantenimiento que corrigió problemas del esquema de la 2.0 y añadió referencias de adjuntos y escenarios de facturación iniciada por el comprador. | Factura, Nota de crédito | XML (envoltorio SOAP) |
| Finvoice 3.0 | Introduce la alineación con la norma europea EN 16931 y mantiene la compatibilidad con la infraestructura bancaria finlandesa. Admite la facturación nacional y transfronteriza. | Factura, Nota de crédito | XML |

Compruebe la versión declarada en su archivo antes de elegir una asignación.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

| Componente | Estado |
| ---------- | ------ |
| Vista previa | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación | ✅ Compatible |

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o de una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en marcha.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Vista previa de una factura Finvoice en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Finvoice de Finlandia</p></figcaption></figure>

## Relacionado

* [Finlandia](finland.md)
* [Documentos electrónicos compatibles](./)
