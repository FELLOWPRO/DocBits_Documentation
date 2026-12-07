---
description: Compatibilidad de DocBits con el documento electrónico SI-UBL 2.0
---

# 🇳🇱 SI-UBL 2.0

Utilice esta página cuando los proveedores neerlandeses envíen facturas SI-UBL 2.0. DocBits lee el XML UBL y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
Un archivo UBL no es automáticamente SI-UBL 2.0. DocBits reconoce el estándar neerlandés por su identificador de personalización, así que compruebe ese identificador en el archivo y la asignación nacional correspondiente.
{% endhint %}

| Propiedad              | Valor                                |
| ---------------------- | ------------------------------------ |
| **País / Región**      | Países Bajos                         |
| **Tipos de documento** | Factura, Nota de crédito             |
| **Formato**            | UBL 2.1 XML                          |
| **Estándar**           | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 es el estándar neerlandés de facturación electrónica basado en OASIS UBL 2.1. Lo mantiene NLCIUS (Netherlands Core Invoice Usage Specification) y está alineado con EN 16931. SI-UBL se utiliza ampliamente en las operaciones B2G y B2B neerlandesas, especialmente a través de la red Peppol.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `SI-UBL 2.0`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Países Bajos](netherlands.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Vista previa de la factura SI-UBL 2.0 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura SI-UBL 2.0 de los Países Bajos</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Países Bajos](netherlands.md)
