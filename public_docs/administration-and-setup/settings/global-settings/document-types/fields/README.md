# Campos

La página **Configuración de campo** de un tipo de documento enumera todos los campos que DocBits extrae o almacena para ese tipo. Aquí decide qué campos necesita la validación y qué grado de confianza de reconocimiento exige cada uno. Abra la página desde la tarjeta del tipo de documento: **Configuración → Procesamiento de Documentos → Tipos de Documento** y, a continuación, **Campos** en la tarjeta.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-es.png" alt="Página Configuración de campo del tipo de documento Factura con los controles deslizantes de reconocimiento, el cuadro Buscar por nombre y el grupo Detalles de la factura"><figcaption><p>La página <strong>Configuración de campo</strong> del tipo de documento Factura. Los interruptores y umbrales de una fila se aplican solo a ese campo.</p></figcaption></figure>

## Descripción general

Cada campo se puede ajustar para optimizar la precisión y la eficiencia de la captura y la validación de datos. Un cambio en esta página se aplica solo al tipo de documento; los demás tipos de documento conservan su propia configuración de campos. Para saber cuándo y por qué cambiar la configuración de los campos, consulte [Propósito y Uso](purpose-and-use.md).

## Qué controla la página

* **Configuración de reconocimiento**: los controles deslizantes **OCR** y **Puntuación de coincidencia** de la parte superior escriben su valor en las celdas **OCR** y **Puntuación de coincidencia** de **todas** las filas de campos del tipo de documento a la vez (los controles deslizantes muestran el valor más alto encontrado en las filas). Después puede cambiar el valor de campos individuales en su propia fila.
* **Restaurar los valores predeterminados** (botón rojo): restablece **toda** la configuración de campos de este tipo de documento, no solo los controles deslizantes: Requerido, Solo lectura, Oculto, Forzar la validación, los umbrales, los nombres para mostrar modificados, Utilizar IA y Cuenta como corrección. Los campos y grupos que haya creado usted se conservan. Surte efecto de inmediato, sin confirmación y sin **Guardar ajustes**; utilícelo solo cuando quiera descartar todos los cambios del tipo de documento.
* **Grupos de campos**: los campos se agrupan por área del documento, por ejemplo *Detalles de la factura*, *Detalles del pago* y *Orden de compra*. **Crear campo** en la cabecera de un grupo añade un campo a ese grupo. **Crear un nuevo grupo** solicita un **Nombre** (sin espacios) y un **Título** y crea el grupo de inmediato. Un grupo creado por usted se puede eliminar con el icono de papelera de su cabecera; los grupos predeterminados están bloqueados.
* **Buscar por nombre**: filtra la lista mientras escribe; coincide con el nombre para mostrar, el nombre técnico y el título del grupo.
* **Guardar ajustes**: guarda los cambios realizados en las filas de campos (interruptores, umbrales, nombres para mostrar). La creación de un campo o de un grupo se guarda de inmediato y no lo necesita; **Restaurar los valores predeterminados** también se aplica de inmediato.
* **Ajustes de datos maestros**: abre los datos maestros de búsqueda del tipo de documento.

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-es.png" alt="Cuadro de diálogo para crear un nuevo grupo de campos"><figcaption><p>El cuadro de diálogo de <strong>Crea un nuevo grupo</strong>.</p></figcaption></figure>

## Las columnas de una fila de campo

* **Campos**: un campo de entrada con el nombre que ven los usuarios (el nombre para mostrar), con el nombre técnico del campo en letra pequeña. Puede editar el nombre para mostrar directamente en la fila y guardarlo con **Guardar ajustes**. El nombre técnico y el tipo de datos no se pueden cambiar.
* **REQUERIDO**: el documento no puede terminar la validación mientras el campo esté vacío.
* **SOLO LECTURA**: el valor se muestra, pero no se puede editar durante la validación.
* **OCULTO**: el campo no se muestra en la interfaz. Al activarlo también se desactivan **Requerido** y **Forzar la validación** en la fila y se bloquean ambas casillas.
* **FORZAR LA VALIDACIÓN**: el valor debe superar las reglas de validación del campo antes de que el documento pueda validarse.
* **Cuenta como corrección**: cuando está desactivado, un cambio del valor de este campo no se cuenta como corrección manual en la tasa de procesamiento sin intervención (touchless). Déjelo activado para los campos normales.
* **Utilizar IA**: si la extracción por IA rellena el campo. **Predeterminado** mantiene el comportamiento integrado del campo; **Sí** y **No** fuerzan el comportamiento para este campo. El final de cada opción (**solicitado** / **no solicitado**) indica qué hace actualmente la extracción con el campo.
* **OCR** y **Puntuación de coincidencia**: umbrales de este campo en concreto. Las filas siempre llevan un valor (50 salvo que se cambie); no existe el comportamiento «vacío significa usar el control deslizante».
* Los iconos al final de la fila: el icono de papelera elimina un campo creado por usted (los campos predeterminados están bloqueados; confirme **¿Está seguro?**), otro icono abre **Actualizar clave de traducción** para la etiqueta del campo y el icono de información muestra una descripción emergente.

La casilla de la cabecera de las columnas **REQUERIDO**, **SOLO LECTURA**, **OCULTO** y **FORZAR LA VALIDACIÓN** activa o desactiva esa columna para todos los campos del tipo de documento a la vez. Si algunos ajustes no se pueden aplicar, un mensaje le pide que revise las filas.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-es.png" alt="Desplegable Utilizar IA de una fila de campo con las opciones Predeterminado, Sí y No"><figcaption><p>El desplegable <strong>Utilizar IA</strong> de una fila.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-es.png" alt="Cuadro de diálogo Actualizar clave de traducción de un campo"><figcaption><p>El cuadro de diálogo <strong>Actualizar clave de traducción</strong>.</p></figcaption></figure>

## Editar un campo

No existe un cuadro de diálogo de edición para un campo existente. Cambie el nombre para mostrar en la celda **Campos** de la fila, cambie los interruptores y umbrales en la misma fila y haga clic en **Guardar ajustes**. El nombre y el tipo de datos de un campo existente no se pueden cambiar; para obtener otro nombre u otro tipo, cree un campo nuevo.

Para mover campos a otro grupo, márquelos en la primera columna, elija **Reasignar el grupo de campo** en el menú de la cabecera de la tabla y seleccione el grupo de destino.

<figure><img src="../../../../../.gitbook/assets/field-reassign-group-20261207-es.png" alt="Cuadro de diálogo para reasignar los campos marcados a otro grupo"><figcaption><p>El cuadro de diálogo para reasignar los campos marcados a otro grupo.</p></figcaption></figure>

## Tipos de documento con subtipos

Al abrirla para un subtipo, la página muestra una segunda pestaña con el nombre del tipo de documento principal y que termina en **Fields (ReadOnly)**, en la que se enumeran, a modo de referencia, los campos heredados del tipo de documento principal; se modifican en el tipo de documento principal.

{% hint style="info" %}
Añadir un campo, incluido un campo que lleva un cargo, se describe paso a paso en [Crear campos con gastos adicionales](new-fields-with-charges.md). El propio cuadro de diálogo se explica en [Agregando y Editando Campos](adding-and-editing-fields.md).
{% endhint %}

## Recomendaciones

* Marque como **Requerido** únicamente los campos que realmente necesite en procesos posteriores, por ejemplo para la exportación. Cada campo requerido bloquea la validación mientras esté vacío.
* Utilice **Forzar la validación** solo para valores críticos, como los importes. Cada campo forzado añade una comprobación manual en cada documento.
* Mantenga los valores de OCR y Puntuación de coincidencia en 50 hasta que observe un patrón de advertencias innecesarias o no emitidas y, entonces, cambie los umbrales solo en las filas de los campos afectados. Mover un control deslizante sobrescribe el valor de todas las filas de campos.
* Pruebe cada cambio con unos cuantos documentos reales del tipo de documento antes de confiar en él. En un entorno de cliente, haga primero el cambio en una organización de prueba.
* Si algo no se comporta como esperaba, consulte [Resolución de problemas](troubleshooting-2.md).
