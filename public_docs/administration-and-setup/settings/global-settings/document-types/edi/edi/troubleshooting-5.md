---
hidden: true
---

# Resolución de problemas

DocBits recibe y lee mensajes EDI; no los envía. Por tanto, los problemas proceden de uno de los cuatro archivos de configuración de los [ajustes de EDI](README.md) o del propio mensaje. Pruebe con **Sample document** y **Run all steps** utilizando el documento afectado.

| Síntoma | Causa probable | Qué comprobar |
| :--- | :--- | :--- |
| Los segmentos relacionados (por ejemplo las líneas de nombre y dirección) no se agrupan | El [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) no incluye el segmento o el bucle | Abra el Structure Descriptor, seleccione el documento afectado como **Sample document** y haga clic en **Run all steps**. |
| El XML transformado está vacío o le falta un valor | La [Transformation](edi-transformation-file-guide.md) no selecciona el segmento que contiene el valor | Compare las expresiones `select` del XSLT con los segmentos de su mensaje. |
| Un campo o una tabla de DocBits está vacío aunque el XML contiene el valor | El XPath de las [Extraction Paths](edi-extraction-paths-file-guide.md) no coincide con la estructura del XML | Copie la ruta del XML transformado de su propio documento. |
| La vista legible se ve mal, pero los valores de los campos son correctos | La hoja de estilos de la [Preview](edi-preview-file-guide.md) | Corrija el archivo PREVIEW. Una vista previa correcta no demuestra el tipo de documento almacenado. |
| Un cambio no tiene efecto | El cambio sigue siendo un borrador, o una versión Custom tiene prioridad sobre la Default | Compruebe qué versión está marcada como **Active** y su estado (Default o Custom). |
| Una nota de crédito se muestra como factura | El código de tipo no está asignado al tipo nota de crédito | Consulte [Una nota de crédito electrónica se reconoce como factura](../credit-note-recognized-as-invoice.md). |

Si un campo figura como «not mapped yet» en las [asignaciones EDI](edi-mappings/README.md), la referencia no tiene ningún elemento de origen para él; añada uno en la Transformation y en las Extraction Paths si su socio lo envía.
