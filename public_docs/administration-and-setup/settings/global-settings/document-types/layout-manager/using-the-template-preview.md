# Usar la vista previa del diseño

El Creador de diseño muestra su diseño en un lienzo y puede mostrar a su lado el **documento de ejemplo** sobre el que se creó el diseño. El documento de ejemplo es la página de prueba de la plantilla: le permite comprobar dónde está cada campo y cada grupo en una página real antes de guardar nada.

Los ejemplos utilizan el tipo de documento **Factura** y uno de sus diseños de **Validación de campos**. Para llegar al creador, consulte [Navegando el Administrador de Diseño](navigating-the-layout-manager.md); en resumen:

1. Vaya a **Configuración → Procesamiento de Documentos → Tipos de Documento**.
2. Localice **Factura** y seleccione **Diseños** en su tarjeta. Se abre **Diseños y reglas de selección**.
3. Seleccione **Editar** en el diseño que quiere comprobar. Para ver un diseño de **Sistema**, clónelo primero: los diseños del sistema se abren en modo de solo lectura.

El creador tiene tres zonas: el panel de la izquierda con las pestañas **Estructura**, **Campos** y **Elementos**, el lienzo en el centro y el panel **Propiedades** a la derecha. La cabecera muestra el nombre del diseño junto con los selectores **Tipo de Documento** y **Tipo de diseño**.

<figure><img src="../../../../../.gitbook/assets/template-preview-builder-overview-en-20261102.png" alt="El Creador de diseño para un diseño de Validación de campos de Factura: el panel izquierdo con las pestañas Estructura, Campos y Elementos, el lienzo en el centro con las pestañas Diseño principal y Tabla y el botón Documento, y el panel Propiedades a la derecha."><figcaption><p><em>Imagen · inglés</em> — El Creador de diseño: estructura y campos a la izquierda, el lienzo del diseño en el centro, propiedades a la derecha.</p></figcaption></figure>

## El lienzo: Diseño principal y Tabla

Dos pestañas se sitúan sobre el lienzo:

- **Diseño principal**: los campos y grupos del diseño. Arrastre campos entre grupos o reordénelos aquí.
- **Tabla**: el área de tabla del diseño, con **AI Extracted table**, **Extracted table** y **PO Tables**. El interruptor situado junto al nombre de la pestaña activa o desactiva esta área.

Al seleccionar un campo en el lienzo, su configuración se abre en el panel **Propiedades** de la derecha.

## Mostrar el documento de ejemplo

Seleccione **Documento** en la barra de pestañas del lienzo. El documento de ejemplo se abre en un panel **Documento** que se desliza sobre la columna Propiedades:

- El panel muestra las páginas del documento de ejemplo, con las áreas del diseño dibujadas encima.
- Las **miniaturas de página** junto a la página: una pequeña imagen por cada página del documento de ejemplo. Seleccione una miniatura para cambiar la vista previa y las áreas dibujadas a esa página.
- **Acercar** y **alejar** en la cabecera del panel hacen la página más grande o más pequeña.
- **Cerrar** (la × en la cabecera del panel) oculta el panel y vuelve a mostrar la columna Propiedades.

El documento de ejemplo sigue disponible mientras edita: organice el diseño en el lienzo y compruebe el resultado con la página real en el panel.

### Sustituir el documento de ejemplo

Seleccione **Cargar** (el botón de flecha hacia arriba) en la cabecera del panel. El panel pasa a un área de carga: suelte un PDF sobre **Arrastre y suelte archivos aquí** o seleccione **Cargar** para elegir un archivo. DocBits lee las imágenes de las páginas del archivo cargado, de modo que la vista previa muestra siempre un documento real.

Conserve como ejemplo un documento típico del tipo que está configurando, para que lo que ve coincida con el aspecto de los documentos en producción. El botón de carga no se ofrece en los diseños de **Sistema** de solo lectura.

<figure><img src="../../../../../.gitbook/assets/template-preview-document-upload-en-20261102.png" alt="El panel Documento del Creador de diseño con el área de carga abierta: la cabecera del panel con los botones de acercar, alejar, cargar y cerrar, y una zona de arrastre con la etiqueta Arrastre y suelte archivos aquí y un botón Cargar."><figcaption><p><em>Imagen · inglés</em> — Sustitución del documento de ejemplo en el panel Documento.</p></figcaption></figure>

## Añadir elementos y ajustar campos

- La pestaña **Elementos** enumera los **Grupos** del diseño y la paleta de **Elementos de formulario**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes y más. Arrastre un elemento al lienzo para añadirlo.

<figure><img src="../../../../../.gitbook/assets/template-preview-form-elements-en-20261102.png" alt="La pestaña Elementos del panel izquierdo del Creador de diseño con la sección Grupos y la paleta de Elementos de formulario, que enumera Text, Label, Check Box, Horizontal Separator, Multi Check Box y Table Of Checkboxes."><figcaption><p><em>Imagen · inglés</em> — La pestaña Elementos: los grupos del diseño y la paleta de Elementos de formulario.</p></figcaption></figure>

- El panel **Propiedades** de la derecha muestra la configuración del campo seleccionado en cuatro secciones: **Visualización**, **Comportamiento**, **Valores y listas** y **Automatización**. El nombre técnico del campo aparece encima de estas secciones. Las opciones disponibles se describen en [Configurar las propiedades de un campo](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/template-preview-field-properties-en-20261102.png" alt="El Creador de diseño con el campo Número de factura seleccionado en el lienzo y su panel Propiedades a la derecha, que muestra el nombre del campo invoice_id y las secciones Visualización, Comportamiento, Valores y listas y Automatización."><figcaption><p><em>Imagen · inglés</em> — El panel Propiedades de un campo seleccionado.</p></figcaption></figure>

## Guardar los cambios

El lienzo y el documento de ejemplo muestran el estado actual del diseño; por sí solos no almacenan nada. Seleccione **Guardar** en la barra superior cuando la disposición le parezca correcta; hasta entonces, sus cambios solo existen en el creador. Qué hace el guardado y cómo llega un diseño a los documentos que lo utilizan se describe en [Guardar y aplicar cambios](save-and-apply-changes.md).
