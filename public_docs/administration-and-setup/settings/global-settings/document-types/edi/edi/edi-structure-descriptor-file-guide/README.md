# Guía del archivo Structure Descriptor de EDI

## 1. Descripción general

El **archivo Structure Descriptor** es un archivo **JSON** que define cómo se agrupan los segmentos EDI repetidos (por ejemplo `N1`–`N4`) en una salida estructurada. Es el primer paso del procesamiento EDI:

* **Análisis preciso** de los segmentos relacionados como unidades individuales.
* **Salida consistente** para la [Transformation](../edi-transformation-file-guide.md) y los sistemas posteriores.

_Encontrará un ejemplo completo con el detalle de los segmentos en_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Acceso y edición básica

#### **Acceso al archivo**

1. En los ajustes, abra la lista de tipos de documentos. Busque el pedido de compra (`PURCHASE_ORDER`) y abra **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-es.png" alt="Configuración EDI de un pedido de compra con la tarjeta JSON debajo de los tres pasos"><figcaption><p>El descriptor está abajo a la izquierda, debajo de la transformación.</p></figcaption></figure>

2. Despliegue **Internacional y otros** y después **EDI**.
3. Abra la tarjeta JSON **Descriptor de estructura** que aparece debajo de los tres pasos. En el editor corresponde a la cuarta pestaña.

#### **Gestión de borradores**

Abra la lista de versiones en la parte superior. En este ejemplo, haga clic en **v1**. DocBits utiliza la versión marcada como **Activo**.

* Seleccione **Editar** para crear un borrador. La versión activa se mantiene intacta.
* **Eliminar borradores**: utilice el icono de papelera 🗑️ para quitar los borradores inactivos que no utilice.
* **Activar cambios**: haga clic en el icono de marca de verificación ✅ de un borrador para aprobar y publicar los cambios.
  * <mark style="color:red;">**Nota**</mark>: al activar una versión nueva, la anterior se **desactiva automáticamente**.
* **Guardar** está desactivado mientras el JSON no sea válido.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-es.png" alt="Editor JSON con la versión activa v1 y los campos del grupo N1"><figcaption><p>En este ejemplo, N1, N2, N3, N4 y PER pertenecen al mismo grupo.</p></figcaption></figure>

## 3. Pruebe con un documento de ejemplo (salida analizada)

Antes de activar los cambios, compruebe cómo agrupa DocBits los segmentos del pedido.

#### Uso

1. En **Documento de ejemplo**, elija el pedido de ejemplo `Beispielbestellung EDI` (`edi_purchase_order.edi`). Para probar con datos propios, cargue un archivo EDI del mismo tipo y selecciónelo aquí.
2. Haga clic en **Ejecutar todos los pasos** y espere a que termine el proceso.
3. Abra **Flujo** y seleccione **XML de origen** en el extremo izquierdo.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-es.png" alt="Flujo con el XML de origen seleccionado y el inicio del archivo EDI procesado debajo del diagrama"><figcaption><p>El XML de origen muestra los grupos antes de la transformación. El XML de DocBits muestra el resultado final.</p></figcaption></figure>

Busque `N1` en el XML de origen. Si hay varias direcciones, compruebe que los segmentos `N2`, `N3` y `N4` correspondan a la dirección correcta.

## 4. Recorrido en vídeo

En la [página de vídeos](../edi-videos.md) encontrará una guía en vídeo para este tipo de archivo.\
Úsela para seguir la configuración, la edición y la previsualización.

**Riesgo:** activar un borrador sustituye de inmediato la versión activa para los documentos EDI nuevos. Valide los cambios en un borrador con **Ejecutar todos los pasos** antes de activarlo.
