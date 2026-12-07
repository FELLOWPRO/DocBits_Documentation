---
hidden: true
---

# Configurar atributos EDI

Una plantilla EDI en DocBits consta de hasta cuatro archivos para un formato E-Doc de un tipo de documento. Todos se gestionan en **Ajustes → Procesamiento de documentos → Tipos de documentos → E-Doc**: abra el grupo de formato (por ejemplo **EDI**) y cada archivo se muestra como una tarjeta con las etiquetas **Default** o **Custom**, su tipo (JSON o XSLT), su versión y su fecha.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-es.png" alt="El formato EDI expandido en la administración de E-Doc con las tarjetas Transformación, Rutas de extracción y Vista previa unidas por flechas y el Descriptor de estructura debajo, cada una con Defecto y su tipo"><figcaption><p>Los tres pasos del formato EDI y el descriptor de estructura en la página de ajustes de E-Doc.</p></figcaption></figure>

Haga clic en una tarjeta para abrir su editor. La página de detalle muestra un desplegable **Version** en la cabecera (la versión en uso está marcada como **Active**), el selector **Sample document**, **Run all steps**, el editor y **Save**. En la vista de código puede volver a aplicar la sangría con **Format**. Al editar un archivo Default se crea primero, como borrador, una copia propia de su organización; active una versión desde el desplegable de versiones para ponerla en producción.

| Archivo | Tipo | Finalidad | Detalles |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Agrupa los segmentos EDI repetidos; DocBits crea después un XML intermedio. | [Guía](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Asigna el XML intermedio al XML estructurado que utiliza DocBits. No es una operación directa de JSON a XML. | [Guía](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | Expresiones XPath que asignan el XML resultante a campos y columnas de tabla de DocBits. | [Guía](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Presentación legible del documento; se configura por separado. | [Guía](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-es.png" alt="El paso Transformación del formato EDI en la pestaña Código, con el desplegable de versiones (v4 Activo), el botón Editar y la hoja de estilos XSLT"><figcaption><p>El editor de Transformación (XSLT) con el desplegable de versiones en la cabecera.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-es.png" alt="El paso Rutas de extracción del formato EDI en la pestaña Código, con la asignación JSON de campos y tablas"><figcaption><p>El editor de Rutas de extracción (JSON) con rutas de campos y tablas.</p></figcaption></figure>

## Pruebe antes de activar

Abra la plantilla que desea comprobar, elija un **Sample document** y haga clic en **Run all steps**. El resultado muestra la salida de la versión seleccionada para que pueda verificarla con un mensaje representativo. Pruebe campos, filas e importes con ejemplos reales y valide un borrador antes de activarlo. Consulte la [descripción general de los ajustes de EDI](README.md) para ver el panorama completo.
