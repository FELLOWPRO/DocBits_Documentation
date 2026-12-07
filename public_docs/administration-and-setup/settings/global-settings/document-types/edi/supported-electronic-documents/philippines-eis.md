---
description: Compatibilidad de DocBits con el documento electrónico PHILIPPINES EIS
---

# 🇵🇭 PHILIPPINES EIS

Utilice esta página cuando reciba documentos del sistema filipino de facturación electrónica (EIS). DocBits lee el contenido XML y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
La entrada no tiene número de publicación. Compruebe el esquema del contenido y el tipo de documento antes de confiar en esta entrada genérica de EIS. Leer un archivo no envía nada a la BIR, y un archivo leído correctamente no es una prueba de que la BIR lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                   |
| ---------------------- | --------------------------------------- |
| **País / Región**      | Filipinas                               |
| **Tipos de documento** | Factura, Recibo oficial                 |
| **Formato**            | XML                                     |
| **Estándar**           | EIS (Electronic Invoicing System - BIR) |

Philippines EIS es el Sistema de Facturación Electrónica de la Oficina de Impuestos Internos (BIR). Su objetivo es digitalizar la facturación y la emisión de recibos de las empresas filipinas, y exige la transmisión electrónica de los datos de ventas al sistema de la BIR para supervisar el cumplimiento fiscal.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `PHILIPPINES EIS`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Filipinas](philippines.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.
* Solo la ruta XML está documentada para esta entrada. Los contenidos JSON no se describen como compatibles.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Vista previa de la factura Philippines EIS en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Philippines EIS</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Filipinas](philippines.md)
