---
description: Compatibilidad de DocBits con el documento electrónico EHF INVOICE 3.0
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Antes de confiar en este formato.** Elija la asignación para el documento de negocio real. Un pedido o un aviso de expedición no es una factura. Resumen del país: [Noruega](norway.md).
{% endhint %}

| Propiedad              | Valor                                             |
| ---------------------- | ------------------------------------------------- |
| **País / Región**      | Noruega                                           |
| **Tipos de documento** | Factura, Nota de crédito                          |
| **Formato**            | UBL 2.1 XML                                       |
| **Estándar**           | EHF Invoice 3.0 (basado en Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 es el estándar noruego de facturación electrónica mantenido por la Agencia de Gestión Pública y Administración Electrónica (Difi). La versión 3.0 está alineada con Peppol BIS Billing 3.0, lo que hace que las facturas electrónicas noruegas sean interoperables en toda la red europea Peppol.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Vista previa de EHF Invoice 3.0 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una EHF Invoice 3.0 de Noruega</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
