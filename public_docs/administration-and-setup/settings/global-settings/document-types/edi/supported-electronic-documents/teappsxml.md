---
description: Compatibilidad de DocBits con el documento electrónico TEAPPSXML
---

# 🇫🇮 TEAPPSXML

<!-- edocs-country-scope -->

Utilice esta página cuando proveedores finlandeses envíen facturas como TEAPPSXML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
La entrada TEAPPSXML no indica una versión de publicación. Compruebe la versión del archivo de origen antes de confiar en la asignación.
{% endhint %}

| Propiedad              | Valor                    |
| ---------------------- | ------------------------ |
| **País / Región**      | Finlandia                |
| **Tipos de documento** | Factura, Nota de crédito |
| **Formato**            | XML                      |
| **Estándar**           | TEAPPSXML                |

TEAPPSXML es un formato finlandés de factura en XML. Figura junto a las versiones 1.3, 2.0, 2.01 y 3.0 de Finvoice, que tienen sus propias entradas; consulte la guía de Finlandia.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `TEAPPSXML`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Finlandia](finland.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada independiente de nota de crédito para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, por lo que debe probar una nota de crédito representativa antes de confiar en ella.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Vista previa de la factura TEAPPSXML en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura TEAPPSXML de Finlandia</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Finlandia](finland.md)
