---
description: Compatibilidad de DocBits con el documento electrónico OIOUBL 2.1
---

# 🇩🇰 OIOUBL 2.1

Utilice esta página cuando los proveedores daneses envíen archivos OIOUBL 2.1. DocBits lee el XML UBL y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
OIOUBL y [Peppol BIS](peppol-bis-3-0.md) son perfiles distintos. La sintaxis UBL por sí sola no indica que un archivo sea OIOUBL, así que compruebe el identificador de perfil del archivo.
{% endhint %}

| Propiedad              | Valor                                              |
| ---------------------- | -------------------------------------------------- |
| **País / Región**      | Dinamarca                                          |
| **Tipos de documento** | Factura, Nota de crédito, Recordatorio, Extracto   |
| **Formato**            | UBL 2.1 XML                                        |
| **Estándar**           | OIOUBL 2.1                                         |

OIOUBL 2.1 es la versión actual del estándar danés de facturación electrónica. Basado en OASIS UBL 2.1, amplía el estándar internacional con reglas de negocio y listas de códigos específicas de Dinamarca, exigidas por el sector público danés.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `OIOUBL 2.1`). Para facturas, están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Dinamarca](denmark.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada de nota de crédito independiente para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, así que pruebe una nota de crédito representativa antes de confiar en ello.
* Recordatorio (Reminder) y Extracto (Statement) son tipos de documento del estándar OIOUBL. La lista de reglas solo tiene una entrada para facturas, así que pruebe estos tipos de documento antes de confiar en ellos.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Vista previa de la factura OIOUBL 2.1 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura OIOUBL 2.1 de Dinamarca</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Dinamarca](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
