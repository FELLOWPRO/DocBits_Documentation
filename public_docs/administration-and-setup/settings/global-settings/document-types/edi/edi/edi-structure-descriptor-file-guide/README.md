# Guía del archivo Structure Descriptor de EDI

## 1. Descripción general

El **archivo Structure Descriptor** es un archivo **JSON** que define cómo se agrupan los segmentos EDI repetidos (por ejemplo `N1`–`N4`) en una salida estructurada. Es el primer paso del procesamiento EDI:

* **Análisis preciso** de los segmentos relacionados como unidades individuales.
* **Salida consistente** para la [Transformation](../edi-transformation-file-guide.md) y los sistemas posteriores.

_Encontrará un ejemplo completo con el detalle de los segmentos en_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Acceso y edición básica

#### **Acceso al archivo**

1. Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos** y abra **E-Doc** del tipo de documento que desea configurar (por ejemplo, _Purchase Order_). Normalmente son los administradores quienes mantienen estos archivos.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Vista anterior de la página E-Doc con el formato EDI desplegado y la fila del JSON STRUCTURE DESCRIPTOR listada sobre TRANSFORMATION, PREVIEW y EXTRACTION PATHS"><figcaption><em>Imagen · inglés</em> — Abra E-Doc para su tipo de documento; el formato EDI enumera sus archivos de configuración.</figcaption></figure>

2. Despliegue el formato **EDI**. Sus pasos se muestran como tarjetas de pipeline, y el Structure Descriptor aparece junto con los demás atributos del formato.
3. Seleccione el **Structure Descriptor** (tipo JSON) para abrirlo.

#### **Gestión de borradores**

El desplegable **Version** de la cabecera enumera las versiones del archivo. La versión marcada como **Active** es la que utiliza DocBits.

* **Crear un borrador**: haga clic en **Edit** (o en el lápiz ✏️ del desplegable) para empezar a editar. El archivo activo no se puede editar directamente.
* **Eliminar borradores**: utilice el icono de papelera 🗑️ para quitar los borradores inactivos que no utilice.
* **Activar cambios**: haga clic en el icono de marca de verificación ✅ de un borrador para aprobar y publicar los cambios.
  * <mark style="color:red;">**Nota**</mark>: al activar una versión nueva, la anterior se **desactiva automáticamente**.
* **Save** está desactivado mientras el JSON no sea válido.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Vista anterior del editor JSON de Structure Descriptor con la lista de versiones a la izquierda, donde la versión 1 aparece marcada como Active y hay un icono de lápiz para crear un borrador"><figcaption><em>Imagen · inglés</em> — El archivo Structure Descriptor con su lista de versiones; el lápiz crea un borrador que puede editar.</figcaption></figure>

## 3. Pruebe con un documento de ejemplo (salida analizada)

El selector **Sample document** y **Run all steps** le permiten comprobar cómo se analiza un archivo EDI cargado con el Structure Descriptor que se muestra en ese momento, antes de activar cualquier cambio.

#### Uso

* Cargue un archivo EDI mediante el proceso de carga habitual.
* Abra el archivo **Structure Descriptor** tal como se describe más arriba.
* En **Sample document**, elija el archivo cargado en la lista de los documentos más recientes, o pegue su ID o URL de documento.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Vista anterior de la página Structure Descriptor con el panel de prueba abierto, donde se ven el campo Document Id y el botón Test" width="560"><figcaption><em>Imagen · inglés</em> — El panel de prueba en la vista anterior; hoy se elige un Sample document y se hace clic en Run all steps.</figcaption></figure></div>

* Haga clic en **Run all steps**.
* La **salida estructurada** resultante aparece junto al editor.

Esto resulta especialmente útil para depurar los mappings y validar las agrupaciones estructurales en tiempo real. Se requiere un documento EDI representativo de su propio formato; el resultado mostrado depende del archivo cargado.

## 4. Recorrido en vídeo

En la [página de vídeos](../edi-videos.md) encontrará una guía en vídeo para este tipo de archivo.\
Úsela para seguir la configuración, la edición y la previsualización.

**Riesgo:** activar un borrador sustituye de inmediato la versión activa para los documentos EDI nuevos. Valide los cambios en un borrador con **Run all steps** antes de activarlo.
