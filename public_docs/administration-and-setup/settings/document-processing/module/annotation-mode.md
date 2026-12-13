# Modo de anotación

El modo de anotación le permite colocar notas directamente en un documento durante la validación. Puede editar, mover o eliminar una nota antes de descargar un PDF anotado. Su administrador debe activar primero la función para la organización. Si un documento contiene anotaciones, estas se incluyen al **exportar a IDM**.

## Activar el modo de anotación

Un administrador abre **Settings → Document Processing → Module → Document Integration → Document Type** y activa **Annotation Mode**. Si no ve el botón de anotación durante la validación, pida a un administrador que compruebe este ajuste y su acceso.

<figure><img src="../../../../.gitbook/assets/dbdc-123-annotation-settings-en-20261101.png" alt="Sección Document Type actual con Workflow Builder y Annotation Mode activados"><figcaption><p><em>Imagen · inglés</em> — La tarjeta Document Type en Settings → Document Processing → Module → Document Integration. En este ejemplo, Annotation Mode aparece activado.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
DocBits Tutorial del modo de anotación: agregar notas en validación y descargar con o sin anotaciones
{% endembed %}

## Añadir una nota durante la validación

1. Abra el documento en la [pantalla de validación](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Seleccione la **burbuja de diálogo** en la barra de herramientas de la derecha. Su información emergente dice **Activate annotation-mode**. Selecciónela de nuevo para salir del modo de anotación.
3. Arrastre sobre la parte del PDF donde debe aparecer la nota. Junto a la zona seleccionada aparece una pequeña barra de herramientas.
4. Seleccione el **lápiz** para abrir **Create/Edit Annotation**. Escriba la nota en **Annotation-Text**. Puede elegir la fuente y el tamaño, usar **Bold** o *Italic* y definir **Text-Color**. **Cancel** cierra el cuadro de diálogo sin aplicar el texto; **Save** lo aplica a la anotación seleccionada.
5. Utilice el botón de **disquete** de la barra de herramientas de la anotación para guardar el cambio. Utilice el botón de **papelera** para eliminar la anotación si ya no la necesita.

<figure><img src="../../../../.gitbook/assets/annotation-mode-toolbar-en.png" alt="Botón de burbuja de diálogo en la barra de herramientas de validación para entrar en el modo de anotación"><figcaption><p><em>Imagen · inglés</em> — Abra el modo de anotación desde la barra de herramientas de validación.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-edit-toolbar-en.png" alt="Barra de herramientas de la anotación con lápiz para editar, disquete para guardar y papelera para eliminar"><figcaption><p><em>Imagen · inglés</em> — La barra de herramientas aparece después de seleccionar una zona del PDF.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-en.png" alt="Cuadro de diálogo Create/Edit Annotation con fuente, tamaño, negrita, cursiva, color de texto, cuadro de texto, Cancel y Save"><figcaption><p><em>Imagen · inglés</em> — Escriba y dé formato a la nota en el cuadro de diálogo de anotación.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-filled-en.png" alt="Cuadro de diálogo de anotación con el texto de ejemplo Please check this amount entered antes de guardar"><figcaption><p><em>Imagen · inglés</em> — Revise la nota antes de seleccionar Save.</p></figcaption></figure>

## Gestionar una nota existente

Seleccione una nota en el modo de anotación para mostrar su barra de herramientas. Utilice el **lápiz** para cambiar el texto o el formato, arrastre la nota seleccionada para moverla o utilice la **papelera** para eliminarla. Puede crear varias anotaciones en el mismo documento. Las anotaciones solo son visibles mientras el modo de anotación está activado y aparecen en el PDF después de guardarse. El botón de burbuja de diálogo no indica si un documento ya tiene notas; active el modo de anotación para verlas.

<figure><img src="../../../../.gitbook/assets/annotation-mode-saved-en.png" alt="Nota de ejemplo guardada en una factura sintética, con los botones de editar, guardar y eliminar debajo"><figcaption><p><em>Imagen · inglés</em> — Una nota guardada sigue visible en el documento en el modo de anotación.</p></figcaption></figure>

Las anotaciones también están disponibles durante la [aprobación de documentos](../../global-settings/document-types/more-settings/approval/README.md), donde puede verlas, añadirlas y modificarlas. Para la salida a través de Infor IDM, consulte [Exportar a IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## Descargar el PDF original o el anotado

En el **Dashboard**, abra el menú de acciones de tres puntos del documento. Elija **Download** para el PDF original o **Download annotated PDF** para la versión con las notas guardadas. La opción anotada aparece después de guardar una anotación. El menú ofrece además **Validate** (abrir la pantalla de validación), **Assign to** (elegir una persona), **Document flow** (ver el [flujo del documento](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)), **Restart** (procesar de nuevo el documento), **Document Logs** (ver la actividad) y **Delete** (eliminar el documento). Utilice estas acciones solo cuando tenga la intención de modificar o inspeccionar el documento. Todas las entradas, sus condiciones y sus efectos se explican en [Acciones de fila](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md).

<figure><img src="../../../../.gitbook/assets/annotation-mode-download-menu-en.png" alt="Menú de acciones del Dashboard con Download para el PDF original y Download annotated PDF para las notas guardadas"><figcaption><p><em>Imagen · inglés</em> — Elija en el menú de acciones del documento la versión de PDF que necesite.</p></figcaption></figure>
