---
description: Soporte de documentos electrónicos UBL 2.1 en DocBits
---

# UBL 2.1

<!-- edocs-country-scope -->

Utilice esta página para archivos UBL 2.1 genéricos que no pertenecen a un estándar específico de un país. DocBits lee el XML UBL y lo utiliza para la vista previa y los campos del documento.

{% hint style="info" %}
UBL 2.1 es una sintaxis, no un perfil nacional. Si su archivo lleva un identificador de perfil nacional o Peppol, utilice la entrada correspondiente, como [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) o [SI-UBL 2.0](si-ubl-2-0.md). Leer un archivo no le conecta a la red Peppol; un punto de acceso es una conexión independiente.
{% endhint %}

| Propiedad            | Valor                                        |
| -------------------- | -------------------------------------------- |
| **País / Región**    | Internacional                                |
| **Tipos de documento** | Factura, Nota de crédito, Pedido, Aviso de expedición |
| **Formato**          | XML UBL 2.1                                  |
| **Estándar**         | OASIS UBL 2.1 (Universal Business Language)  |

UBL 2.1 (Universal Business Language) es el estándar abierto de OASIS para documentos comerciales. Sirve de base para muchos estándares nacionales de facturación electrónica, entre ellos Peppol BIS, XRechnung (variante UBL), OIOUBL y SI-UBL. DocBits procesa facturas UBL 2.1 genéricas que no coinciden con ningún estándar específico de un país.

Existen las siguientes entradas para UBL 2.1:

| Etiqueta de formato exacta | Tipo de documento |
| --- | --- |
| `UBL 2.1` | Factura |
| `UBL 2.1 CREDITNOTE` | Nota de crédito |
| `UBL 2.1 ORDER` | Pedido |
| `UBL 2.1 ORDER RESPONSE` | Respuesta al pedido |
| `UBL 2.1 DESPATCH ADVICE` | Aviso de expedición (albarán de entrega) |

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `UBL 2.1`). Existen entradas independientes para cada tipo de documento UBL (véase la tabla anterior). La [guía Internacional](international.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Vista previa de factura UBL 2.1 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura UBL 2.1</p></figcaption></figure>

## Relacionados

* [Documentos electrónicos compatibles](./)
* [Guía Internacional](international.md)
