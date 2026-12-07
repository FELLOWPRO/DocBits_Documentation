---
description: Compatibilidad de DocBits con el documento electrónico TAIWAN EGUI
---

# 🇹🇼 TAIWAN EGUI

<!-- edocs-country-scope -->

Utilice esta página cuando reciba facturas uniformes gubernamentales de Taiwán (eGUI) en XML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
La entrada cubre eGUI como una única familia, sin número de publicación. Compruebe el esquema XML real de su archivo y pruebe facturas electrónicas representativas.
{% endhint %}

| Propiedad              | Valor                                        |
| ---------------------- | -------------------------------------------- |
| **País / Región**      | Taiwán                                       |
| **Tipos de documento** | Factura (Uniform Invoice), Nota de crédito   |
| **Formato**            | XML                                          |
| **Estándar**           | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI es el sistema electrónico de factura uniforme gubernamental (Government Uniform Invoice) gestionado por el Ministerio de Finanzas. Es un estándar de facturación electrónica obligatorio para todas las transacciones comerciales en Taiwán, con facturas almacenadas en la plataforma gubernamental e identificadas mediante un formato único de número de factura.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `TAIWAN EGUI`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Taiwán](taiwan.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada independiente de nota de crédito para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, por lo que debe probar una nota de crédito representativa antes de confiar en ella.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Vista previa de la factura Taiwan eGUI en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Taiwan eGUI</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Taiwán](taiwan.md)
