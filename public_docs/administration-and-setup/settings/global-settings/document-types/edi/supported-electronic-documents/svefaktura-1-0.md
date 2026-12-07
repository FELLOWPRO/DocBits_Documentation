---
description: Compatibilidad de DocBits con el documento electrónico SVEFAKTURA 1.0
---

# 🇸🇪 SVEFAKTURA 1.0

<!-- edocs-country-scope -->

Utilice esta página cuando proveedores suecos sigan enviando archivos Svefaktura 1.0. DocBits lee el XML UBL y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
Svefaktura 1.0 es un formato heredado. Manténgalo separado de [Peppol BIS Billing 3.0](peppol-bis-3-0.md) y compruebe qué perfil espera el destinatario.
{% endhint %}

| Propiedad              | Valor          |
| ---------------------- | -------------- |
| **País / Región**      | Suecia         |
| **Tipos de documento** | Factura        |
| **Formato**            | UBL XML        |
| **Estándar**           | Svefaktura 1.0 |

Svefaktura 1.0 es el formato sueco de facturación electrónica basado en UBL, mantenido por la Asociación Sueca de Autoridades Locales y Regiones (SFTI). Aunque la facturación electrónica sueca más reciente ha pasado a Peppol BIS, Svefaktura 1.0 sigue en uso y se admite para el procesamiento de documentos heredados.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `SVEFAKTURA 1.0`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Suecia](sweden.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Vista previa de la factura Svefaktura 1.0 en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Svefaktura 1.0 de Suecia</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Suecia](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
