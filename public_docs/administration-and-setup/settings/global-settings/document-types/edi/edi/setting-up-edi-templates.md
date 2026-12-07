---
hidden: true
---

# Configurar atributos EDI

Una plantilla EDI en DocBits consta de hasta cuatro archivos para un formato E-Doc de un tipo de documento. Todos se gestionan en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**: abra el grupo de formato (por ejemplo **EDI**) y cada archivo se muestra como una tarjeta con las etiquetas **Default** o **Custom**, su tipo (JSON o XSLT), su versión y su fecha.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Vista anterior de la página de ajustes de E-Doc con los cuatro archivos de plantilla EDI del tipo de documento PURCHASE_ORDER: Structure Descriptor, Transformation, Preview y Extraction Paths"><figcaption><p>Los archivos de plantilla EDI de un tipo de documento en la página de ajustes de E-Doc.</p></figcaption></figure>

Haga clic en una tarjeta para abrir su editor. La página de detalle muestra un desplegable **Version** en la cabecera (la versión en uso está marcada como **Active**), el selector **Sample document**, **Run all steps**, el editor y **Save**. En la vista de código puede volver a aplicar la sangría con **Format**. Al editar un archivo Default se crea primero, como borrador, una copia propia de su organización; active una versión desde el desplegable de versiones para ponerla en producción.

| Archivo | Tipo | Finalidad | Detalles |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Agrupa los segmentos EDI repetidos; DocBits crea después un XML intermedio. | [Guía](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Asigna el XML intermedio al XML estructurado que utiliza DocBits. No es una operación directa de JSON a XML. | [Guía](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | Expresiones XPath que asignan el XML resultante a campos y columnas de tabla de DocBits. | [Guía](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Presentación legible del documento; se configura por separado. | [Guía](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="El editor de plantilla Transformation para el formato EDI del tipo de documento PURCHASE_ORDER, con la lista de versiones con una insignia Active, el editor de código XSLT y los botones Format y Save."><figcaption><p>El editor de Transformation (XSLT) con la lista de versiones a la izquierda.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="El editor de plantilla Extraction Paths para el formato EDI del tipo de documento PURCHASE_ORDER, con el archivo JSON con rutas de extracción de campos y tablas."><figcaption><p>El editor de Extraction Paths (JSON) con rutas de campos y tablas.</p></figcaption></figure>

## Pruebe antes de activar

Abra la plantilla que desea comprobar, elija un **Sample document** y haga clic en **Run all steps**. El resultado muestra la salida de la versión seleccionada para que pueda verificarla con un mensaje representativo. Pruebe campos, filas e importes con ejemplos reales y valide un borrador antes de activarlo. Consulte la [descripción general de los ajustes de EDI](README.md) para ver el panorama completo.
