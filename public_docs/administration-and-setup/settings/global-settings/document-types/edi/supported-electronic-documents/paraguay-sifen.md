---
description: Compatibilidad de DocBits con el documento electrónico PARAGUAY SIFEN (DTE, SIFEN y SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Utilice esta página cuando los proveedores paraguayos envíen facturas electrónicas como XML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura. Esta página cubre las entradas DTE, SIFEN y SIFEN 150.

{% hint style="info" %}
Las tres entradas no son intercambiables, así que compruebe cuál corresponde a su archivo. Leer un archivo no envía nada a SIFEN, y un archivo leído correctamente no es una prueba de que SIFEN lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                                         |
| ---------------------- | ------------------------------------------------------------- |
| **País / Región**      | Paraguay                                                      |
| **Tipos de documento** | Factura, Nota de crédito, Nota de débito, Retención           |
| **Formato**            | XML                                                           |
| **Estándar**           | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

## Entradas y versiones

| Etiqueta de formato exacta | Significado | Tipos de documento |
| -------------------------- | ----------- | ------------------ |
| `PARAGUAY DTE` | Documento tributario electrónico paraguayo (DTE), regulado por la Subsecretaría de Estado de Tributación (SET). Cubre facturas y notas de crédito electrónicas con identificación fiscal RUC y categorías de impuestos. | Factura, Nota de crédito |
| `PARAGUAY SIFEN` | SIFEN es el sistema nacional integrado de facturación electrónica gestionado por la SET. Los documentos electrónicos se envían a SIFEN para su validación y reciben un código de control único (CDC). | Factura, Nota de crédito, Nota de débito, Retención |
| `PARAGUAY SIFEN 150` | Versión 150 del esquema de SIFEN, con reglas de validación y requisitos de campos actualizados. | Factura, Nota de crédito |

## Cómo lo trata DocBits

Para facturas, cada entrada tiene clasificación, transformación, vista previa y rutas de extracción. La [guía de Paraguay](paraguay.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: para `PARAGUAY DTE` y `PARAGUAY SIFEN` la lista de reglas solo tiene una entrada de clasificación para notas de crédito, y `PARAGUAY SIFEN 150` no tiene ninguna. No se informó de ningún componente propio de transformación, vista previa o extracción para las notas de crédito. Puede aplicarse una asignación compartida o de reserva, así que pruebe una nota de crédito representativa antes de confiar en ello.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Vista previa de la factura Paraguay SIFEN en DocBits"><figcaption><p>Vista previa predeterminada de DocBits de una factura Paraguay SIFEN</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Paraguay](paraguay.md)
