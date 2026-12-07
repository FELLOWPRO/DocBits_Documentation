---
description: Soporte de documentos electrónicos TURKEY E-ARSIV en DocBits
---

# 🇹🇷 TURKEY E-ARSIV

<!-- edocs-country-scope -->

Utilice esta página cuando reciba facturas e-Arşiv de Turquía. DocBits lee el XML UBL-TR y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
La entrada no identifica una publicación concreta de UBL-TR, por lo que debe comprobar el perfil y la estructura del documento de su archivo. Leer un archivo no envía nada a la GİB, y un archivo leído correctamente no es prueba de que la GİB lo haya aceptado.
{% endhint %}

| Propiedad            | Valor                                         |
| -------------------- | --------------------------------------------- |
| **País / Región**    | Turquía                                       |
| **Tipos de documento** | Factura de archivo                          |
| **Formato**          | XML UBL-TR                                    |
| **Estándar**         | e-Arşiv Fatura (GİB - Administración Tributaria) |
| **Destinatario**     | No registrado en el sistema e-Fatura          |

Turkey e-Arşiv (e-Archive) se utiliza para las facturas emitidas a destinatarios que no están registrados en el sistema turco e-Fatura. Las facturas e-Arşiv se almacenan en la plataforma de la GİB (Gelir İdaresi Başkanlığı) y pueden entregarse a los destinatarios en PDF o en papel. DocBits procesa el formato XML UBL-TR.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `TURKEY E-ARSIV`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Turquía](turkey.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Vista previa de factura Turkey E-Arsiv en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Turkey E-Arsiv</p></figcaption></figure>

## Relacionados

* [Documentos electrónicos compatibles](./)
* [Guía de Turquía](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
