# Activación y gestión de scripts

## Guía en vídeo: gestionar scripts

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/es.mp4" %}
Gestionar los scripts de un tipo de documento
{% endembed %}

El vídeo muestra la lista de scripts con filtro y orden, la activación y desactivación de scripts, la copia, el historial de versiones y la eliminación con confirmación.

Los administradores usan **Scripts** para gestionar las reglas de procesamiento de un tipo de documento. Esta guía muestra dónde encontrar los scripts, cómo activarlos o desactivarlos y cómo cambiar de forma segura un script ya publicado.

## Buscar un script

**Requisitos previos:** el módulo **Document Script** debe estar habilitado para su organización (de lo contrario no se muestra el enlace **Scripts**) y el editor necesita una cuenta de administrador. Sin acceso, el editor muestra una tarjeta **No access**.

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. En el tipo de documento que quiera gestionar, seleccione **Scripts**. La página muestra la lista de scripts de ese tipo de documento. También puede abrir la lista desde el icono de scripts de la pantalla de validación.
3. Busque por nombre, tipo de documento, subtipo de documento o disparador, o use **Todo**, **Activo** e **Inactivo** (con contadores) para acotar la lista.
4. Abra la ventana de **filtro** para filtrar por **Evento desencadenante** y por un intervalo de fechas (**Modificado de** / **Modificado a**). **Aplicar** aplica el filtro y **Borrar Filtros** lo restablece.
5. Elija el orden con los botones de ordenación: **Execution order** (predeterminado), **A-Z**, **Z-A**, modificados más recientes o más antiguos primero.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-es.png" alt="La ventana de filtro abierta de la lista de scripts"><figcaption><p>La ventana de filtro de la lista de scripts.</p></figcaption></figure>

Cada tarjeta muestra el nombre del script, su orden de ejecución como una etiqueta numerada, el disparador, la versión, quién lo creó y lo modificó por última vez, y el estado. Una insignia **Standard** marca un script predeterminado que proporciona DocBits: es de solo lectura y no se puede eliminar. El lápiz abre el editor; el icono de copiar duplica el script (el cuadro de diálogo sugiere el nombre «<nombre> (Copy)»); el icono de papelera elimina el script tras una confirmación. **Nuevo** abre el editor para crear un script nuevo. Cuando todavía no existe ningún script, la página muestra **No scripts yet** con un botón para crear uno.

### Trabajar con varios scripts a la vez

Seleccione varias tarjetas para mostrar la barra de selección. Ofrece **Activate**, **Deactivate**, **Copy** y **Delete** para todos los scripts seleccionados; la eliminación pide confirmación («Delete Multiple Scripts?») y omite los scripts **Standard**. En la barra es visible un botón **Export**, pero la exportación todavía no está disponible.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-es.png" alt="Lista de scripts ordenada por orden de ejecución; cada tarjeta muestra junto al nombre una etiqueta numerada con el orden de ejecución"><figcaption><p>La etiqueta numerada de cada tarjeta es el orden de ejecución del script.</p></figcaption></figure>

## Definir el orden de ejecución

Use **Execution order** para controlar la secuencia de los scripts que tienen el **mismo disparador**: los números más bajos se ejecutan primero. Los scripts con disparadores distintos se ejecutan en el orden de los pasos de procesamiento (por ejemplo, **After Extraction** antes de **Before Validation**), con independencia de sus números. Los scripts con el disparador **All** se ejecutan después de los scripts de los disparadores específicos.

1. Abra el script en el editor.
2. Introduzca un número entero a partir de 0 en el campo **Execution order**. Deje el campo vacío para mantener 0.
3. Guarde el script. Las letras, los decimales y los números negativos se rechazan con un mensaje de error en el campo y no se guarda nada.

Si cambia el orden de ejecución y después activa una versión, DocBits guarda primero el script y solo activa la versión cuando ese guardado se ha realizado correctamente.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-editor-es.png" alt="Editor de scripts con el campo Execution order a la derecha del selector del disparador"><figcaption><p>El orden de ejecución en el editor de scripts.</p></figcaption></figure>

## Activar o desactivar un script

Use el interruptor **Activo/Inactivo** de la tarjeta del script. El cambio se guarda de inmediato; los contadores de la lista se actualizan para mostrar el resultado. Un script inactivo sigue disponible para consultarlo o editarlo, pero no se ejecuta durante el procesamiento de documentos.

**Compruebe el estado después de crear un script.** Tras guardar un script nuevo, mire el interruptor **Activo/Inactivo** de su tarjeta y páselo a **Inactivo** si el script es solo un borrador o un ejemplo de prueba.

## Cambiar un script existente

1. Seleccione la tarjeta del script o su icono de lápiz. Una versión publicada es de solo lectura, así que no puede escribir sobre ella directamente.
2. En **Historial de versiones**, seleccione el icono de lápiz de la versión que quiera cambiar. Esto crea un **Borrador** a partir de esa versión.
3. Edite el borrador y seleccione el icono **Guardar**. Revise el nombre, el tipo de documento, el disparador y el código antes de guardar.
4. Pruebe el script modificado procesando documentos representativos en un entorno de pruebas (el editor no tiene un botón **Test**). Cuando esté listo, seleccione el icono de verificación del borrador en **Historial de versiones** para convertir esa versión en la activa. DocBits avisa de que los cambios sin guardar se pierden al activar otra versión.
5. Vuelva a la lista de Scripts y compruebe el interruptor **Activo/Inactivo** de la tarjeta. La versión marcada como **ACTIVO** en el Historial de versiones indica la versión seleccionada; el interruptor de la tarjeta controla si el script se ejecuta.

<figure><img src="../../../../../.gitbook/assets/dbdc654-script-script-published-version-es-20261011.png" alt="Versión publicada del script mostrada como solo lectura con un mensaje para clonarla como borrador"><figcaption><p>Una versión publicada no se puede editar directamente. Use el lápiz del Historial de versiones para crear un borrador.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc654-script-script-editable-draft-es-20261011.png" alt="Borrador editable en el Historial de versiones junto a la versión activa del script"><figcaption><p>Guarde y revise el borrador antes de convertirlo en la versión activa.</p></figcaption></figure>

### Historial de versiones

**Show Version History** abre una lista con todas las versiones del script. Cada versión muestra su estado (**DRAFT**, **ACTIVE** o **APPROVED**), el usuario y las acciones siguientes; use **Load more** para ver versiones más antiguas.

* **Mark as Active** (icono de verificación): convierte la versión en la activa.
* **Restore Version**: restaura una versión anterior. No se ofrece para la versión activa ni para la aprobada.
* **Create Draft** (icono de lápiz): crea un borrador editable a partir de la versión.
* **Delete Draft**: elimina un borrador. Solo se ofrece para borradores y solo mientras el script tenga más de una versión.

Al activar otra versión, DocBits avisa de que los cambios sin guardar se pierden. **Undo Unsaved Changes** en la barra de herramientas descarta sus ediciones sin guardar.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-es.png" alt="El editor de scripts con el panel de historial de versiones abierto"><figcaption><p>El editor de un script publicado con el panel del historial de versiones.</p></figcaption></figure>

Para ver ejemplos de scripts y las funciones disponibles, consulte [Programación en DocBits](scripting-in-docbits/README.md).
