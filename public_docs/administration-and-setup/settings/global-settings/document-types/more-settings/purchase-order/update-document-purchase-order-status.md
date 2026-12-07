# Actualizar Estado de Orden de Compra de Documentos

**Actualizar el estado de la orden de compra del documento** mantiene el estado del pedido de compra que se muestra en el panel en sintonía con el pedido. Cuando cambia el estado del pedido de compra vinculado, cambia con él el valor de **Estado de OC** del documento, de modo que los usuarios pueden ver en el panel si el pedido sigue abierto, recibido o cerrado sin abrir el documento.

El interruptor se configura por tipo de documento. Para ver el estado de OC en el panel, el campo también debe estar disponible y visible como columna.

Necesita acceso de administrador para editar la configuración de los tipos de documentos. Debe haber una orden de compra vinculada al documento para poder actualizar su estado.

## Activar la configuración

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. Busque el tipo de documento utilizado para los documentos vinculados a la OC, como **Factura**, y seleccione el engranaje de su tarjeta para abrir **Más Ajustes**.
3. Expanda **Orden de compra**. Busque **Actualizar el estado de la orden de compra del documento** y actívelo. El icono de ayuda junto al interruptor explica la opción dentro de la aplicación.

<figure><img src="../../../../../../.gitbook/assets/dbdc696-document-types-es-20261011.png" alt="Página de Tipos de Documento con la tarjeta Factura y su engranaje de Más Ajustes"><figcaption>Abra la configuración del tipo de documento que utiliza.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc696-po-settings-es-20261011.png" alt="Sección Orden de compra de Más Ajustes con el interruptor Actualizar el estado de la orden de compra del documento"><figcaption>El interruptor de actualización de estado en la configuración de Orden de compra.</figcaption></figure>

## Mostrar un estado de OC en el panel

1. Vuelva al panel y seleccione el engranaje situado encima de la tabla de documentos.
2. Abra **Configuración de columnas** desde el menú de ajustes avanzados.
3. Seleccione **Agregar campo desde el tipo de documento**, elija el tipo de documento y busque **Estado de OC**. Si ese campo está disponible, selecciónelo, elija **Agregar a Columnas visibles** y luego seleccione **Hecho**.

El cuadro de diálogo de columnas contiene **Columnas ocultas** y **Columnas visibles**. Utilice las flechas para mover una columna seleccionada entre ambas. Consulte [Cambiar columnas del documento](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md) para ver la guía completa de columnas. Si **Estado de OC** no aparece para el tipo seleccionado, pida a un administrador que compruebe su campo y la configuración de búsqueda; el interruptor de visualización por sí solo no crea un campo inexistente.

<figure><img src="../../../../../../.gitbook/assets/dbdc696-dashboard-columns-es-20261011.png" alt="Cuadro de diálogo Configuración de columnas del panel con Columnas ocultas, Columnas visibles y Agregar campo desde el tipo de documento"><figcaption>Elija qué columnas aparecen en el panel.</figcaption></figure>

## Comprobar la búsqueda de la orden de compra

En **Ajustes → Procesamiento de documentos → Tipos de documentos → Campos → Ajustes De Datos Maestros**, expanda **Búsqueda de datos maestros** y luego **Order Header Lookup**. Compruebe que existe la asignación del campo de OC requerido y que la búsqueda correspondiente tiene **Disparador Automático** cuando se necesita una búsqueda automática. La captura siguiente muestra la lista de configuraciones. Una cruz roja significa que **Disparador Automático** está desactivado en esa fila.

<figure><img src="../../../../../../.gitbook/assets/dbdc696-lookup-po-header-es-20261011.png" alt="Página Búsqueda de datos maestros con las configuraciones de búsqueda Supplier Lookup, Order Header Lookup y Order Line Lookup"><figcaption>Compruebe las filas de búsqueda reales del tipo de documento.</figcaption></figure>

Para obtener ayuda con la configuración de una búsqueda, consulte [Configuración de Datos Difusos con Datos Maestros](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Verificar con un documento conocido

Utilice un documento que esté vinculado a una orden de compra de prueba. Cambie el estado de esa orden de compra mediante su proceso habitual, actualice el panel y compruebe la columna **Estado de OC** del documento. Si el estado no se actualiza, revise el vínculo de OC del documento, la configuración de búsqueda y si el campo se agregó al panel.
