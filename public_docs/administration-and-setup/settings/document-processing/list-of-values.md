# Listas de valores

## Descripción general

Una lista de valores ofrece opciones predefinidas para un campo, por ejemplo tipos de factura o monedas. Cada entrada tiene un **Valor** almacenado y puede tener **Sinónimos** y **Etiquetas** traducidas. Use las listas al configurar los desplegables en [Campos](../global-settings/document-types/fields/) y la validación de campos.

Las listas y las entradas pueden limitarse a una suborganización. Las traducciones controlan la etiqueta que se muestra para un idioma; el valor subyacente permanece igual.

Cambie una lista cuando cambien sus datos maestros, por ejemplo cuando se introduce un nuevo tipo de factura. Los campos y las reglas de validación que se refieren a una lista leen sus entradas, así que compruebe dónde se usa una lista antes de renombrar o eliminar sus entradas.

## Cómo acceder

Abra **Ajustes → Procesamiento de documentos** (grupo **Procesamiento de documentos** de la barra lateral), despliegue **Búsqueda de datos maestros** y seleccione **Lista de valores**.

Use **Listas de búsqueda** en el panel izquierdo para encontrar una lista y seleccione después su nombre. Sus entradas aparecen a la derecha. Un número junto al nombre de la lista muestra la cantidad de entradas cargadas. La carpeta con estrella identifica una lista definida por el sistema.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-es.png" alt="Listas de valores con los nombres configurados ocultos."><figcaption><p>Listas de valores con los nombres configurados ocultos.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-es.png" alt="Invoice Type seleccionada en el panel izquierdo; la barra de herramientas muestra Ordenar por: Valor con A-Z y Z-A, Importar CSV y Añadir fila sobre la tabla con Valor, Suborganización, Sinónimos, Idioma y Etiqueta"><figcaption><p>Al seleccionar una lista se abre su tabla de entradas. La barra de herramientas ofrece ordenar, <strong>Importar CSV</strong> y <strong>Añadir fila</strong>.</p></figcaption></figure>

### La tabla de entradas

La barra de herramientas encima de la tabla ofrece **Ordenar por: Valor** con **A-Z** y **Z-A**, **Importar CSV** y **Añadir fila**. La tabla tiene las columnas **Valor**, **Suborganización**, **Sinónimos**, **Idioma** y **Etiqueta**, además de un menú **Acciones** por fila.

- Seleccione el encabezado **Valor**, **Suborganización** o **Sinónimos** para ordenar por esa columna.
- Arrastre un encabezado de columna para cambiar el orden de las columnas. El orden solo se recuerda en su navegador, por lo que no cambia para otros usuarios.
- Use la casilla de una fila o la casilla del encabezado para seleccionar todas las filas. Con filas seleccionadas aparece encima de la tabla un control de copia para **Duplicar**.

## Cómo crear o eliminar una lista

### Crear una lista nueva

1. Seleccione **Nuevo** encima de los nombres de las listas.
2. Introduzca un **Nombre**. El nombre solo puede contener letras y guiones bajos y debe ser único; un nombre existente se rechaza con «Already exists».
3. Si lo desea, seleccione **Suborganizaciones** para limitar el ámbito de la lista. Déjelo vacío si la lista debe estar disponible para toda la organización.
4. **Guardar** crea la lista. La **X** cierra el diálogo sin crear una lista nueva.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-es-20261031.png" alt="Nuevo abre el diálogo vacío Crear nueva lista con Nombre, Suborganizaciones, X y Guardar. Esta vista no muestra una lista guardada."><figcaption><p>Nuevo abre el diálogo vacío Crear nueva lista con Nombre, Suborganizaciones, X y Guardar. Esta vista no muestra una lista guardada.</p></figcaption></figure>

### Eliminar una lista

Para una lista creada por su organización, abra el menú de tres puntos junto a su nombre y seleccione **Eliminar**. Un diálogo de confirmación pregunta si desea eliminarla. Confirme únicamente la lista prevista. Las listas definidas por el sistema no tienen menú de eliminación.

## Cómo añadir, editar o quitar valores de una lista existente

### Añadir valores manualmente

1. Seleccione la lista en el panel izquierdo.
2. Pulse **Añadir fila** encima de su tabla. El formulario **Crear valores** se abre debajo de la tabla.
3. Introduzca el **Valor** almacenado y, si corresponde, su **Suborganización**.
4. Si lo desea, añada **Sinónimos**. Pulse **Enter** después de cada uno para que quede como una etiqueta (chip).
5. En **Traducciones**, seleccione un **Idioma** e introduzca una **Etiqueta** no vacía. Una entrada nueva necesita al menos una traducción completa.
6. **Guardar** almacena la entrada; **Cancelar** cierra el formulario sin guardarla.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-es-20261031.png" alt="Añadir fila abre Crear valores debajo de la tabla: Valor, Suborganización, Sinónimos, Idioma, Etiqueta y Añadir traducción. Guardar crea la entrada; Cancelar descarta el borrador sin guardar."><figcaption><p>Añadir fila abre Crear valores debajo de la tabla: Valor, Suborganización, Sinónimos, Idioma, Etiqueta y Añadir traducción. Guardar crea la entrada; Cancelar descarta el borrador sin guardar.</p></figcaption></figure>

### Editar valores existentes

Seleccione una fila para abrir su formulario **Editar valor** debajo de la tabla, o use la opción de edición en el menú **Acciones** de la fila. Modifique los campos editables y seleccione **Guardar cambios**. **Cancelar** o la **X** del encabezado del formulario descarta la edición sin guardar. Al seleccionar de nuevo la misma fila se cierra el formulario. Los campos protegidos permanecen de solo lectura; el valor almacenado también puede estar bloqueado cuando ya hay traducciones.

El menú de la fila ofrece además **Duplicar**. Para duplicar varias entradas, seleccione sus casillas y use el control de copia encima de la tabla. La duplicación crea entradas adicionales.

### Eliminar valores

Para una entrada creada por su organización, el menú **Acciones** de la fila incluye **Eliminar**. **Eliminar** quita la entrada de inmediato. No hay diálogo de confirmación ni deshacer, así que elíjalo solo para una entrada que desee quitar. (En cambio, al eliminar una lista completa sí se pide confirmación.) Las entradas definidas por el sistema no ofrecen esta acción.

## Importar valores desde CSV

Use **Importar CSV** para añadir o actualizar muchas entradas de la lista seleccionada a la vez, en lugar de introducirlas una por una con **Añadir fila**. Úselo para la carga inicial de una lista grande de datos maestros o para actualizaciones masivas periódicas desde otro sistema.

1. Seleccione la lista en el panel izquierdo y elija **Importar CSV** en la barra de herramientas. Se abre el diálogo **Importar valores desde CSV** para esa lista.
<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-es.png" alt="Diálogo Importar valores desde CSV con los enlaces de CSV de ejemplo, Archivo, Delimitador, Suborganización e Idioma de la columna label, Cerrar e Importar CSV"><figcaption><p>El diálogo <strong>Importar valores desde CSV</strong> de la lista seleccionada. No se ha elegido ningún archivo, por lo que <strong>Importar CSV</strong> sigue desactivado.</p></figcaption></figure>

2. Si necesita una plantilla, descargue **CSV de ejemplo: un idioma** o **CSV de ejemplo: varios idiomas** en el diálogo.
3. Elija el **Archivo** (un archivo `.csv`).
4. Defina el **Delimitador**. El valor predeterminado es `;`; también está disponible `,`. Elija el que use realmente su archivo; de lo contrario, no se reconoce el encabezado.
5. Si lo desea, seleccione una **Suborganización** (solo se muestra si su organización tiene suborganizaciones) para asignarle las entradas importadas.
6. Para un archivo antiguo de un solo idioma con una columna `label`, defina **Idioma de la columna label**. El valor predeterminado es inglés; no hace falta en archivos con una columna por idioma.
7. Seleccione **Importar CSV**. El botón permanece desactivado hasta que se elige un archivo. **Cerrar** abandona el diálogo sin importar.

**Formato del archivo**

- La primera línea nombra las columnas. Los nombres no distinguen mayúsculas de minúsculas y el orden no importa.
- `value` es obligatorio. Añada al menos una columna de idioma con los códigos de idioma `en-us`, `de`, `fr`, `es-es`, `it`, `nl` o `zh`. Una columna `synonyms` es opcional.
- Solo se escriben las celdas rellenadas. Una celda vacía, o una columna de idioma que falta en el archivo, deja sin cambios la etiqueta existente en ese idioma, de modo que un archivo de un solo idioma nunca elimina etiquetas de otros idiomas.
- Las entradas que ya existen en la lista se actualizan en lugar de duplicarse; el mismo valor no debe aparecer dos veces en un archivo.
- Un valor puede tener como máximo 100 caracteres y una etiqueta como máximo 255.

Tras la importación, el diálogo indica cuántos valores y etiquetas se crearon y actualizaron. Si el archivo se rechaza, el diálogo enumera las filas afectadas con el motivo, por ejemplo una columna `value` ausente, una columna de idioma no admitida o un valor duplicado, y no se almacena nada del archivo. Corrija las filas e importe de nuevo.

## Añadir traducciones a sus valores

En el formulario de la entrada, elija el **Idioma** e introduzca su **Etiqueta**. Los idiomas disponibles son inglés, alemán, francés, español, italiano, neerlandés y chino. Seleccione **Añadir traducción** para otro idioma y etiqueta. Complete o quite las filas de traducción vacías adicionales antes de guardar. Cuando hay una fila de traducción que se puede quitar, su papelera elimina esa traducción del formulario; guarde el formulario para almacenar el cambio.

## Listas y filas definidas por el sistema

Las listas del sistema se marcan con un icono de carpeta con estrella y no se pueden eliminar. Pueden contener entradas adicionales creadas por su organización.

Las entradas definidas por el sistema y las traducciones heredadas tienen campos protegidos. Use los controles editables para las entradas y traducciones propias de su organización. La ausencia de la acción **Eliminar** identifica una entrada protegida; una lista del sistema puede contener tanto entradas protegidas como entradas creadas por la organización.

## Tutorial en vídeo: Datos maestros y listas de valores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/es.mp4" %}
Fuentes de datos maestros, listas de valores y ajustes de datos maestros en DocBits
{% endembed %}

El vídeo muestra las fuentes de datos maestros, las listas de valores y los ajustes de datos maestros de un tipo de documento.
