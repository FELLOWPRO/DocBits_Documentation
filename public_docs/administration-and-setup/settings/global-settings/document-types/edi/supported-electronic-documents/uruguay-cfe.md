---
description: Soporte de documentos electrónicos URUGUAY CFE en DocBits (genérico, CFE 24, CFE 25 y e-Factura)
---

# 🇺🇾 URUGUAY CFE

<!-- edocs-country-scope -->

Utilice esta página cuando proveedores uruguayos envíen documentos tributarios electrónicos (CFE) en XML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura. Esta página cubre la entrada CFE genérica, las versiones de esquema 24 y 25 y e-Factura.

{% hint style="info" %}
Confirme la versión del esquema CFE de su archivo y utilice la entrada correspondiente. Leer un archivo no envía nada a la DGI, y un archivo leído correctamente no es prueba de que la DGI lo haya aceptado.
{% endhint %}

| Propiedad            | Valor                                        |
| -------------------- | -------------------------------------------- |
| **País / Región**    | Uruguay                                      |
| **Tipos de documento** | e-Factura, e-Ticket, Nota de crédito, Nota de débito |
| **Formato**          | XML                                          |
| **Estándar**         | CFE (Comprobante Fiscal Electrónico)         |

El tipo de documento de nota de crédito tiene su propia página: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Entradas y versiones

| Etiqueta de formato exacta | Significado | Tipos de documento |
| --- | --- | --- |
| `URUGUAY CFE` | Entrada genérica. CFE es el estándar uruguayo de documento tributario electrónico, regulado por la DGI (Dirección General Impositiva). Abarca e-Factura (tipo 111), e-Ticket (tipo 101) y sus variantes de nota de crédito y de débito. | e-Factura, e-Ticket, Nota de crédito, Nota de débito |
| `URUGUAY CFE 24` | Versión de esquema 24. La utilizan muchos documentos existentes; incluye los campos exigidos por la DGI, como el CAE (Código de Autorización Electrónico). | e-Factura, Nota de crédito |
| `URUGUAY CFE 25` | Versión de esquema 25, con reglas de validación y requisitos de campos actualizados para los documentos presentados a la DGI. | e-Factura, Nota de crédito |
| `URUGUAY E-FACTURA` | El tipo de documento de factura electrónica dentro de CFE (tipo 111), utilizado en las transacciones B2B formales entre entidades registradas con RUT. | e-Factura |

## Cómo lo gestiona DocBits

Para facturas, cada entrada tiene clasificación, transformación, vista previa y rutas de extracción. La [guía de Uruguay](uruguay.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: para `URUGUAY E-FACTURA` y `URUGUAY E-NOTA CREDITO`, la lista de reglas solo tiene una entrada de clasificación para notas de crédito. No se informó de ningún componente dedicado de transformación, vista previa o extracción para notas de crédito. Puede aplicarse una asignación compartida o alternativa, por lo que debe probar una nota de crédito representativa antes de confiar en ella.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Vista previa de factura Uruguay CFE en DocBits"><figcaption><p>Vista previa predeterminada de DocBits de una factura Uruguay CFE</p></figcaption></figure>

## Relacionados

* [Documentos electrónicos compatibles](./)
* [Guía de Uruguay](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
