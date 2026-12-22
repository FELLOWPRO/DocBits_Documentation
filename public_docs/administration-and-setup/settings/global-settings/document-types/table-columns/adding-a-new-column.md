# Añadir una nueva columna

Añada una columna cuando deba capturarse por línea un valor que las columnas predeterminadas no cubren, como un centro de coste, un número de proyecto o un número de artículo interno.

## Antes de empezar

* Decida a qué **tabla** pertenece la columna. La mayoría de los tipos de documento tienen una tabla (por ejemplo, `INVOICE_TABLE`). Si la lista está vacía, haga clic primero en **Crear nueva tabla**; el cuadro de diálogo solo pide un nombre de tabla.
* Decida el **tipo**: **Amount** para dinero, **Number** para cantidades, **Date**, **BOOLEAN** para sí/no y **STRING** para todo lo demás. El desplegable muestra exactamente estas etiquetas. El tipo no se puede cambiar después de guardar.
* Compruebe si ya existe una **columna predeterminada** con el mismo significado pero oculta. Las columnas ocultas aparecen en la lista con el indicador *Hidden* activado; muéstrela en lugar de crear un duplicado.

## Pasos

1. Abra **Settings → Document Processing → Document Types** y haga clic en el enlace **Tables** del pie de la tarjeta del tipo de documento. La página se titula *Table columns* y solo está disponible para los administradores.
2. Haga clic en **Agregar nueva columna de tabla**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-es.png" alt="Cuadro de diálogo Agregar nueva columna de tabla con Título, ¿Se requiere columna?, Seleccionar el tipo de columna y Seleccionar tabla"><figcaption><p>Agregar nueva columna de tabla</p></figcaption></figure>

3. Rellene el cuadro de diálogo:

| Campo | Qué introducir |
|---|---|
| **Title** | Etiqueta que ve el usuario en la pantalla de validación, por ejemplo `Cost Centre`. Use solo letras y números (la indicación del cuadro de diálogo dice *Only use Words and numbers*). Los espacios se convierten en guiones bajos; se rechazan las diéresis y los guiones. DocBits deriva de ella el *Column name* técnico en mayúsculas (`COST_CENTRE`). |
| **Is column required?** | Márquela cuando el documento no deba aprobarse mientras la columna esté vacía en alguna fila. |
| **Select column type** | Consulte la lista de tipos anterior. |
| **Select Table** | La tabla que recibe la columna. Aparece preseleccionada cuando el tipo de documento tiene una o dos tablas. |

4. Haga clic en **Proceder**. Un cuadro de confirmación recuerda que la nueva columna se aplica a **todas las facturas futuras de todos los proveedores**, no solo al documento abierto.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-es.png" alt="Cuadro de confirmación «¿Crear una nueva columna de tabla?» con los botones Cancelar y Crear columna"><figcaption><p>Confirme antes de que la columna se cree para todos los proveedores.</p></figcaption></figure>

5. Tras crear la columna, revise sus ajustes en la lista. Read Only y Hidden empiezan desactivados. Use AI comienza en Predeterminado; una columna propia normalmente no se solicita así. Elija Sí si la extracción estructurada debe solicitarla.

## Después de añadirla

* La columna está **vacía en los documentos existentes**. Se rellena en los documentos cargados o reiniciados después del cambio.
* En el caso de proveedores con **reglas entrenadas**, abra uno de sus documentos en el entrenamiento de tablas y asigne la nueva columna; de lo contrario, la columna permanece vacía para ese proveedor. Consulte [Defining tables and columns](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Para la extracción estructurada por IA, seleccione Sí en Use AI de la columna propia y compruebe la vista previa. Crear la columna no basta para solicitarla. Revise asignaciones e instrucciones del proveedor, reprocese un documento de prueba y compruebe el resultado.
* Añada la columna al **mapeo de exportación** si el ERP debe recibirla; consulte [Export](../../../document-processing/export/README.md).

## Mensajes

| Mensaje | Significado |
|---|---|
| *Column name already exists* | Ya hay una columna con este nombre técnico en la tabla, posiblemente una columna predeterminada oculta. Elija otro título o desmarque *Hidden* en la columna existente. |
| *Another column with this name already exists.* | El servidor encontró una columna con este nombre al guardar. Elija otro título. |
| *Column name already exists – Please activate it in Table Column settings* | Un mensaje general que aparece cuando falla la creación de la columna. Si el nombre no está ocupado, compruebe el título y el tipo e inténtelo de nuevo; si sigue fallando, contacte con el soporte. |
| *No table exists. Please create table before creating columns.* | El tipo de documento aún no tiene tabla: haga clic primero en **Crear nueva tabla**. |

Para saber cómo usa la IA las columnas, consulte [Structured Output para tablas](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
