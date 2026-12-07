---
description: Soporte de documentos electrónicos TURKEY E-FATURA en DocBits
---

# 🇹🇷 TURKEY E-FATURA

<!-- edocs-country-scope -->

Utilice esta página cuando reciba facturas e-Fatura de contribuyentes turcos registrados. DocBits lee el XML UBL-TR y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
La entrada no identifica una publicación concreta de UBL-TR, por lo que debe comprobar el perfil y la estructura del documento de su archivo. Leer un archivo no envía nada a la GİB, y un archivo leído correctamente no es prueba de que la GİB lo haya aceptado.
{% endhint %}

| Propiedad            | Valor                                   |
| -------------------- | --------------------------------------- |
| **País / Región**    | Turquía                                 |
| **Tipos de documento** | Factura, Nota de crédito              |
| **Formato**          | XML UBL-TR                              |
| **Estándar**         | e-Fatura (GİB - Administración Tributaria) |
| **Destinatario**     | Contribuyente registrado en e-Fatura    |

Turkey e-Fatura es el estándar principal de factura electrónica exigido por la GİB (Administración Tributaria) para las transacciones B2B entre contribuyentes registrados. Las facturas se intercambian a través de integradores registrados y de la plataforma de la GİB. El formato utiliza UBL-TR, la versión localizada de UBL para Turquía, con campos específicos turcos para la identificación fiscal TCKN/VKN.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `TURKEY E-FATURA`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Turquía](turkey.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada independiente de nota de crédito para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, por lo que debe probar una nota de crédito representativa antes de confiar en ella.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Vista previa de factura Turkey E-Fatura en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Turkey E-Fatura</p></figcaption></figure>

## Relacionados

* [Documentos electrónicos compatibles](./)
* [Guía de Turquía](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
