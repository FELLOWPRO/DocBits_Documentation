# Resumen de XRechnung

[Validación de facturas electrónicas con las reglas de KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Introducción

XRechnung es un estándar alemán de facturación electrónica para la administración pública. Se basa en el estándar europeo EN 16931 y existe en dos sintaxis técnicas: **UBL** (Universal Business Language) y **CII** (Cross Industry Invoice). DocBits lee facturas XRechnung, extrae sus datos estructurados a campos de DocBits y puede exportar el resultado a sistemas Infor. Las versiones y los límites exactos por país figuran en las guías por país que se indican más abajo.

## Versiones de XRechnung en esta documentación

| Versión | Sintaxis | Asignación de campos | Exportación de ejemplo |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [Asignación de campos CII](versions/xrechnung-3-0.md) | [Ejemplo UBL](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | no se documenta por separado | [Ejemplo](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [Asignación de campos CII](versions/xrechnung-3-0.md) | [Ejemplos](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | no se documenta por separado | [Ejemplos](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [Asignación de campos CII](versions/xrechnung-3-0.md) | [Ejemplos](../e-invoice-examples/README.md) |

La página de asignación de campos cubre la sintaxis CII de las versiones 1.2, 2.1, 3.0, 3.0.1 y 3.0.2. Los archivos de ejemplo de la página [Ejemplos de facturas electrónicas](../e-invoice-examples/README.md) son UBL (más un ejemplo de Cross Industry Invoice).

## Flujo de datos

1. **Extracción**: DocBits analiza el XML según la versión y la sintaxis de XRechnung (CII o UBL).
2. **Asignación de campos**: los valores extraídos se asignan a los campos estándar de DocBits.
3. **Alineación con el ERP**: los campos de DocBits se asignan a los campos del mensaje de factura de proveedor de Infor (el BOD `SyncSupplierInvoice`, un documento de negocio XML definido por Infor).
4. **Exportación**: los datos asignados se exportan al sistema Infor.

## Estándares en los que se basa la asignación

* **UN/CEFACT CII**: la base de la estructura XML CII de XRechnung.
* **OAGIS**: el estándar en el que se basan los BOD de Infor.
* **EN 16931**: el estándar europeo de facturación electrónica.

## Páginas relacionadas

* [Configurar XRechnung](configuration.md): los archivos que mantiene un administrador.
* [Vista previa estándar](standard-preview.md): la visualización legible de una XRechnung.
* [Ejemplos de facturas electrónicas](../e-invoice-examples/README.md).
* [Formatos, versiones y guías por país de eDocs](../supported-electronic-documents/README.md).
