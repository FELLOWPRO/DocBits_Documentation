---
description: Compatibilidad de DocBits con el documento electrónico PEPPOL BIS 3.0
---

# 🇪🇺 PEPPOL BIS 3.0

Utilice esta página cuando los proveedores envíen facturas como Peppol BIS Billing 3.0, el perfil europeo habitual de factura electrónica. DocBits lee el XML UBL y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
Leer un archivo Peppol en DocBits no le conecta a la red Peppol. Recibir archivos a través de un punto de acceso es una conexión aparte. Para Alemania, consulte también [XRechnung](../xrechnung/). Las facturas, los pedidos, las respuestas de pedido y los avisos de expedición de Peppol tienen entradas independientes.
{% endhint %}

| Propiedad              | Valor                                             |
| ---------------------- | ------------------------------------------------- |
| **País / Región**      | Unión Europea / Internacional |
| **Tipos de documento** | Factura, Nota de crédito                          |
| **Formato**            | UBL 2.1 XML                                       |
| **Estándar**           | Peppol BIS Billing 3.0                            |

Peppol BIS Billing 3.0 es el perfil europeo de facturación electrónica utilizado en toda la red Peppol. Se basa en OASIS UBL 2.1 e implementa la norma europea EN 16931 de facturación electrónica. Peppol permite el intercambio transfronterizo de facturas B2B y B2G a través de Access Points certificados.

Existen las siguientes entradas Peppol:

| Etiqueta de formato exacta | Tipo de documento |
| -------------------------- | ----------------- |
| `PEPPOL BIS 3.0` | Factura |
| `PEPPOL ORDER 3.0` | Pedido (Purchase Order) |
| `PEPPOL ORDER RESPONSE 3.0` | Respuesta de pedido (Order Response) |
| `PEPPOL DESPATCH ADVICE 3.0` | Aviso de expedición (albarán) |

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `PEPPOL BIS 3.0`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Internacional](international.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.
* Peppol BIS 3.0 es uno de varios perfiles basados en UBL. Compare los identificadores de personalización y de perfil de su archivo con las entradas [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) y la entrada genérica [UBL 2.1](ubl-2-1.md).

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Vista previa de la factura Peppol BIS 3.0 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Peppol BIS 3.0</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía Internacional](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
