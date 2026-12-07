---
description: Compatibilidad de DocBits con el documento electrónico MYINVOIS
---

# 🇲🇾 MYINVOIS

Utilice esta página cuando los proveedores malasios envíen documentos MyInvois como UBL 2.1 XML. DocBits lee el XML y rellena con él los campos de la factura.

{% hint style="info" %}
DocBits lee la ruta XML de este formato. La plataforma nacional también acepta JSON, pero esto no significa que la importación JSON esté disponible en esta asignación de DocBits. Leer un archivo no envía nada a la LHDN, y un archivo leído correctamente no es una prueba de que la LHDN lo haya aceptado.
{% endhint %}

| Propiedad              | Valor                                                 |
| ---------------------- | ----------------------------------------------------- |
| **País / Región**      | Malasia                                               |
| **Tipos de documento** | Factura, Nota de crédito, Nota de débito, Autofactura |
| **Formato**            | UBL 2.1 XML                                    |
| **Estándar**           | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)          |

MyInvois es el sistema de facturación electrónica de Malasia gestionado por la Agencia Tributaria (LHDN). Exige que las facturas se envíen al portal MyInvois para su validación, donde reciben un identificador único. El sistema utiliza UBL 2.1; consulte los anuncios de la LHDN para conocer las fechas de implantación vigentes según el tamaño de su empresa.

## Cómo lo trata DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `MYINVOIS`). Las facturas y las notas de crédito tienen cada una su propia entrada de regla con clasificación, transformación, vista previa y rutas de extracción. La [guía de Malasia](malaysia.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**; los ajustes de su organización tienen prioridad sobre los valores predeterminados.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Vista previa de la factura MyInvois en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura MyInvois de Malasia</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Malasia](malaysia.md)
