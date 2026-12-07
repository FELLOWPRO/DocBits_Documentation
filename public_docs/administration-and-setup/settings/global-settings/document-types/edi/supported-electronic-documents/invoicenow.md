---
description: Compatibilidad de DocBits con el documento electrónico INVOICENOW
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Antes de confiar en este formato.** Compruebe los identificadores de perfil de Singapur. Un perfil nacional y Peppol BIS genérico pueden compartir sintaxis UBL sin compartir todas las reglas de negocio. Resumen del país: [Singapur](singapore.md).
{% endhint %}

| Propiedad              | Valor                    |
| ---------------------- | ------------------------ |
| **País / Región**      | Singapur                 |
| **Tipos de documento** | Factura, Nota de crédito |
| **Formato**            | UBL 2.1 XML (Peppol)     |
| **Estándar**           | InvoiceNow (IMDA)        |

InvoiceNow es la iniciativa nacional de facturación electrónica de Singapur, construida sobre la red Peppol y liderada por la IMDA (Infocomm Media Development Authority). Permite a las empresas intercambiar facturas electrónicas estructuradas a través de Peppol Access Points mediante el formato UBL 2.1.

## InvoiceNow SG

DocBits también tiene una entrada **InvoiceNow SG**. Es la localización específica de Singapur del estándar Peppol BIS Billing: amplía el modelo base de Peppol con reglas de negocio propias de Singapur, el tratamiento del GST y los requisitos de identificación con UEN (Unique Entity Number). Ambas entradas utilizan UBL 2.1 XML, la misma vista previa y el mismo conjunto de componentes, por lo que se describen en esta página. Compruebe los identificadores de perfil de Singapur en su archivo para saber cuál se aplica.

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

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Vista previa de la factura InvoiceNow en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura InvoiceNow de Singapur</p></figcaption></figure>

## Relacionado

* [Singapur](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Documentos electrónicos compatibles](./)
