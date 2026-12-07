---
description: Compatibilidad de DocBits con el documento electrónico KSEF (genérico, FA2 y FA3)
---

# 🇵🇱 KSEF

Utilice esta página cuando los proveedores polacos envíen facturas como KSeF XML. DocBits lee el XML y lo utiliza para la vista previa y los campos de la factura. Esta página cubre la entrada genérica de KSeF y las versiones de esquema FA(2) y FA(3).

{% hint style="info" %}
FA(2) y FA(3) utilizan estructuras diferentes, así que compruebe qué esquema utiliza su archivo y pruebe la entrada correspondiente. Leer un archivo no envía una factura a KSeF, y un archivo leído correctamente no es una prueba de que KSeF lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                    |
| ---------------------- | ---------------------------------------- |
| **País / Región**      | Polonia                                  |
| **Tipos de documento** | Factura, Nota de crédito, Factura rectificativa |
| **Formato**            | XML                                      |
| **Estándar**           | KSeF (Krajowy System e-Faktur)           |

KSeF es el Sistema Nacional de Facturación Electrónica de Polonia, gestionado por el Ministerio de Finanzas y utilizado por las empresas polacas registradas a efectos de IVA.

## Entradas y versiones

| Etiqueta de formato exacta | Esquema | Tipos de documento |
| -------------------------- | ------- | ------------------ |
| `KSEF` | Entrada genérica | Factura, Nota de crédito, Factura rectificativa |
| `KSEF FA2` | FA(2), la segunda versión del esquema. Define la estructura XML de las facturas estructuradas (faktury): datos del vendedor y del comprador, líneas, tipos de IVA y condiciones de pago. | Factura, Factura rectificativa |
| `KSEF FA3` | FA(3), la versión más reciente del esquema. Añade tipos de documento adicionales, un mejor tratamiento de las facturas rectificativas y reglas de validación actualizadas, alineadas con la normativa polaca del IVA. | Factura, Factura rectificativa |

## Cómo lo trata DocBits

Cada entrada de la tabla tiene su propia regla con clasificación, transformación, vista previa y rutas de extracción para facturas. La [guía de Polonia](poland.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Pruebe facturas rectificativas representativas del esquema que reciba (FA(2) o FA(3)).

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Vista previa de una factura KSeF FA(3) en DocBits"><figcaption><p>Vista previa predeterminada de DocBits de una factura KSeF FA(3) de Polonia</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Polonia](poland.md)
