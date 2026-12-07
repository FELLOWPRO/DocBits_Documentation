# Configurar subtipos

Use un subtipo de documento cuando facturas del mismo tipo de documento necesiten campos diferentes, un diseño de validación distinto o sus propios scripts de procesamiento. Primero [cree un subtipo](document-sub-types.md#agregar-un-subtipo), después abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, elija el tipo de documento y abra **Subtipos de Documentos**. En la fila del subtipo, abra **Acciones** (los tres puntos). El menú ofrece **Campos**, **Creador de diseño** y **Guiones**; también contiene [Copiar, Editar y Borrar](using-actions.md).

<figure><img src="../../../../.gitbook/assets/subtype-actions-menu-es.png" alt="Menú de acciones de un subtipo de documento que muestra Campos, Creador de diseño, Guiones, Copiar, Editar y Borrar"><figcaption><p>Elija la parte del subtipo que desea configurar.</p></figcaption></figure>

## Campos

Seleccione **Campos** para decidir qué información ven e introducen los usuarios en este subtipo. Puede crear un campo en un grupo, marcar un campo existente como requerido, de solo lectura u oculto, y ajustar las opciones de reconocimiento. Seleccione **Guardar ajustes** después de hacer cambios. La página tiene una segunda pestaña que lleva el nombre del tipo de documento principal y termina en **Fields (ReadOnly)**; muestra los campos heredados del tipo de documento principal. Consulte [Agregar y Editar Campos](fields/adding-and-editing-fields.md) para los pasos, [Configuración de las propiedades de los campos](fields/configuring-field-properties-1.md) para las opciones de columna y [Ajustes de datos maestros](fields/master-data-settings.md) cuando un campo deba usar datos de búsqueda.

<figure><img src="../../../../.gitbook/assets/subtype-fields-es.png" alt="Configuración de campos en español para un subtipo de factura, con grupos de campos, columnas de propiedades y Guardar ajustes"><figcaption><p>Configuración de campos de un subtipo de factura.</p></figcaption></figure>

## Creador de diseño

Seleccione **Creador de diseño** para organizar los grupos y campos de la pantalla de validación de documentos. El lado izquierdo muestra los elementos; el lado derecho acepta un documento de ejemplo para la vista previa. Revise el resultado y seleccione **Guardar** cuando el diseño esté listo. La [guía del Creador de Diseño](../../../setup/document-types/layout-builder.md) explica los elementos, la vista previa del documento y cómo guardar un diseño.

<figure><img src="../../../../.gitbook/assets/subtype-layout-es.png" alt="Creador de diseño en español para un subtipo de factura, con grupos, carga de vista previa y Guardar"><figcaption><p>Diseño del subtipo antes de añadir un documento de ejemplo.</p></figcaption></figure>

## Guiones

Seleccione **Guiones** para ver los scripts de este subtipo. En una lista vacía, seleccione **Nuevo** o **Crear script** para empezar. La búsqueda y los filtros **Todo**, **Activo** e **Inactivo** ayudan a encontrar scripts existentes. Siga [Creación y edición de scripts](script/creating-and-editing-scripts.md) para crear uno, y [Activación y gestión de scripts](script/script-activation-and-management.md) antes de activarlo para el procesamiento.

<figure><img src="../../../../.gitbook/assets/subtype-scripts-es.png" alt="Lista vacía de scripts en español para un subtipo de factura, con Nuevo y los filtros de estado"><figcaption><p>Un subtipo sin scripts muestra una lista vacía.</p></figcaption></figure>
