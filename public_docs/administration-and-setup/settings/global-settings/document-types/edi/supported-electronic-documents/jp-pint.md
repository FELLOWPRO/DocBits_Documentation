---
description: Compatibilidad de DocBits con el documento electrónico JP PINT
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Antes de confiar en este formato.** La autofacturación es una variante del proceso de negocio, no una elección de idioma. Compruebe el identificador de personalización y la variante configurada. Resumen del país: [Japón](japan.md).
{% endhint %}

| Propiedad              | Valor                                          |
| ---------------------- | ---------------------------------------------- |
| **País / Región**      | Japón                                          |
| **Tipos de documento** | Factura                                        |
| **Formato**            | UBL 2.1 XML                                    |
| **Estándar**           | JP PINT (Peppol International Model for Japan) |

JP PINT es la implementación japonesa del modelo de factura Peppol International (PINT). Adapta el estándar global de Peppol a los requisitos empresariales de Japón, incluida la compatibilidad con el sistema de facturas cualificadas (適格請求書) introducido por la Ley del Impuesto sobre el Consumo revisada.

## Autofacturación

DocBits también tiene una entrada **JP PINT Self-Billing** para la variante de autofacturación. En la autofacturación, el comprador emite la factura en nombre del proveedor, como permite la legislación fiscal japonesa bajo determinadas condiciones. Sigue la misma estructura JP PINT con los roles de las partes invertidos y se muestra en DocBits como factura autoemitida (Self-Billed Invoice). La autofacturación es una variante del proceso de negocio, no una elección de idioma: compruebe el identificador de personalización de su archivo para saber qué variante se aplica.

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

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Vista previa de la factura JP PINT en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura JP PINT de Japón</p></figcaption></figure>

## Relacionado

* [Japón](japan.md)
* [Documentos electrónicos compatibles](./)
