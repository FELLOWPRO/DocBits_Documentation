# Columnas y correcciones

[AI Table](README.md) · [Structured Output para tablas](structured-output.md)

## Cambiar una columna

### Elegir la columna correcta (reasignar)

Úsalo cuando un valor está en la columna equivocada, por ejemplo cuando el importe neto está en *Importe total* o *Cantidad* está vacía aunque la factura la tenga.

1. Haz clic en el **nombre de la columna** en el encabezado.
2. Elige la columna de tabla configurada a la que pertenecen realmente los valores.

<figure><img src="../../../.gitbook/assets/ai-table-map-column-es.png" alt="La lista de nombres de columna abierta sobre la columna Descripción"><figcaption><p>Haz clic en el nombre de la columna y elige cuál debe ser. Desplázate por la lista para ver todas las columnas de tabla configuradas.</p></figcaption></figure>

DocBits reformatea la tabla de inmediato, solo para este documento. Si la columna que has elegido ya la usa otra columna, un diálogo *¿Reasignar "…"?* avisa de que la otra columna quedará sin asignar. Confirma para continuar; la otra columna muestra entonces el icono de error *Seleccione una columna para mapear desde el menú desplegable* para que también puedas elegirle una columna.

### El menú de tres puntos

<figure><img src="../../../.gitbook/assets/ai-table-column-menu-es.png" alt="Menú de tres puntos con Eliminar columna y Extract From"><figcaption><p>El menú de tres puntos de una columna, aquí Descripción. Se abre hacia la izquierda, debajo de los tres puntos de esa columna.</p></figcaption></figure>

| Entrada | Qué hace |
| --- | --- |
| **Eliminar columna** | Oculta la columna. Una confirmación indica *Las modificaciones se descartarán*; elige **Hecho**. La tabla se reconstruye sin la columna. Usa **Restaurar columna de tabla** en la barra de herramientas del pie para recuperar las columnas ocultas. |
| **Desactivar columna** | Para una columna que has añadido tú: la oculta sin volver a ejecutar la IA. |
| **Formato de cantidad** | Solo para columnas de importes. Elige cómo se leen los números (separadores de decimales y de miles). **Auto** deja que DocBits decida. |
| **Extract From** | Indica a la IA que tome el valor de la línea **Above** o **Below** de la etiqueta de la columna. Déjalo vacío si el valor está en el lugar habitual. |

### Barra de herramientas del pie

<figure><img src="../../../.gitbook/assets/ai-table-footer-toolbar-es.png" alt="Iconos de la barra de herramientas del pie para la tabla"><figcaption><p>Los iconos de la tabla en el pie de la pantalla de validación, de izquierda a derecha.</p></figcaption></figure>

| Icono (tooltip) | Qué hace |
| --- | --- |
| **Ir a la vista de extracción de tabla** | Abre el entrenamiento de tabla clásico. Si el documento tiene una tabla AI, DocBits avisa: *La tabla ya fue extraída por la IA. ¿Desea entrenarla manualmente? Una vez que guarde las reglas, estas se usarán primero, y la IA extraerá la tabla solo si no encuentra filas. Las reglas de tabla guardadas se aplican a todos los documentos de este tipo en su organización que DocBits reconoce como del mismo formato, incluso si provienen de otros proveedores.* |
| **Añadir columnas vacías** | Abre **Configuración de columnas** para añadir columnas configuradas que la IA no ha rellenado, de modo que puedas escribir los valores a mano. |
| **Mostrar columnas no asignadas** / **Ocultar columnas no asignadas** | Muestra u oculta las columnas que ha devuelto la IA y que no están asignadas a una columna configurada. Por defecto están ocultas. La elección se guarda con el documento. Mientras se muestran estas columnas, una columna no asignada que contenga valores puede retener el documento. Asigna la columna, vuelve a ocultar las columnas no asignadas o usa **Ignorar validación de tabla**. Las columnas vacías y las que hayas eliminado no bloquean. |
| **Extracción de la tabla de bloque para este proveedor** | Desactiva la extracción de tabla para este diseño, no para el nombre del proveedor. El bloqueo se aplica a todos los documentos del mismo tipo de documento de tu organización que DocBits asigna a este diseño, incluidos los de otros proveedores. |
| **Eliminar tabla** | Vacía la tabla en el editor. |
| **Agregar nueva columna de tabla** | Añade una columna personalizada. Solo administradores. |
| **Añadir nueva fila de tabla** | Añade una fila vacía. |
| **Ignorar validación de tabla** | Ignora la validación de tabla de este documento. |
| **Restaurar columna de tabla** | Recupera todas las columnas que has eliminado. |

<figure><img src="../../../.gitbook/assets/ai-table-columns-settings-es.png" alt="Diálogo Configuración de columnas con dos listas"><figcaption><p>Configuración de columnas: mueve columnas de <em>Columnas disponibles</em> a <em>Columnas en la tabla</em> con los botones de flecha y elige después <strong>Hecho</strong>.</p></figcaption></figure>

**¿Cómo reviso una columna desplazada?** · [Revisión del documento](../../../practice/50-cases.md#set-2)
