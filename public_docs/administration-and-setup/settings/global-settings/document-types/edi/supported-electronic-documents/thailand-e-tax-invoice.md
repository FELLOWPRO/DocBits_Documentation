---
description: Compatibilidad de DocBits con el documento electrónico THAILAND E-TAX INVOICE
---

# 🇹🇭 THAILAND E-TAX INVOICE

<!-- edocs-country-scope -->

Utilice esta página cuando proveedores tailandeses envíen facturas e-Tax. DocBits lee el XML estructurado, que también puede estar incrustado en un archivo PDF/A-3, y lo utiliza para la vista previa y los campos de la factura.

{% hint style="info" %}
DocBits lee los datos XML. La verificación de la firma digital y la entrega al Departamento de Ingresos (Revenue Department) no forman parte de la lectura del archivo y requieren comprobaciones independientes. Conserve el XML original o el PDF con su XML incrustado.
{% endhint %}

| Propiedad              | Valor                                          |
| ---------------------- | ---------------------------------------------- |
| **País / Región**      | Tailandia                                      |
| **Tipos de documento** | Factura fiscal, Recibo                         |
| **Formato**            | XML (incrustado en PDF/A-3)                    |
| **Estándar**           | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice es el estándar de factura fiscal y recibo electrónicos regulado por el Departamento de Ingresos (Revenue Department). Utiliza un formato híbrido similar a ZUGFeRD, que incrusta datos XML estructurados en un documento PDF/A-3. El sistema exige la firma digital con un certificado emitido por una CA tailandesa.

## Cómo lo gestiona DocBits

DocBits tiene una entrada de formato propia para este estándar (etiqueta exacta: `THAILAND E-TAX INVOICE`). Para facturas están disponibles la clasificación, la transformación, la vista previa y las rutas de extracción. La [guía de Tailandia](thailand.md) enumera los componentes de configuración exactos. Puede comprobar o sobrescribir la asignación en **Configuración → Procesamiento de Documentos → Tipos de documento → E-Doc**; la configuración de su organización tiene prioridad sobre los valores predeterminados.

## Límites

* Notas de crédito: la lista de reglas no tiene una entrada independiente de nota de crédito para este formato. Una transformación puede clasificar una nota de crédito mediante la asignación de factura, por lo que debe probar una nota de crédito representativa antes de confiar en ella.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Vista previa de Thailand e-Tax Invoice en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una Thailand e-Tax Invoice</p></figcaption></figure>

## Relacionado

* [Documentos electrónicos compatibles](./)
* [Guía de Tailandia](thailand.md)
