# Guardar y aplicar cambios

Los cambios realizados en el Creador de diseño no surten efecto hasta que los guarda. Al guardar, el diseño queda almacenado para el tipo de documento, de modo que los documentos nuevos lo utilicen.

## Guardar los cambios

Después de editar el diseño, seleccione **Guardar** en la parte superior derecha de la cabecera o pulse **Ctrl+S** (**Cmd+S** en un Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-es.png" alt="Cabecera del Creador de diseño con el nombre del diseño, el Tipo de Documento y el Tipo de diseño a la izquierda y los iconos de acciones con el botón Guardar atenuado a la derecha"><figcaption><p>La cabecera del Creador de diseño sin cambios: <strong>Guardar</strong> aparece atenuado.</p></figcaption></figure>

Mientras trabaja, la cabecera muestra el estado de sus cambios:

- **Guardar** aparece atenuado mientras el diseño no ha cambiado: no hay nada que almacenar.
- **Cambios no guardados** aparece en cuanto modifica el diseño, incluido cambiarle el nombre. Entonces **Guardar** está disponible.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-es.png" alt="Cabecera del Creador de diseño con el indicador Cambios no guardados, Deshacer disponible y Guardar activo"><figcaption><p>El indicador <strong>Cambios no guardados</strong> aparece mientras el diseño todavía no se ha guardado.</p></figcaption></figure>

Tras guardar correctamente, el indicador se sustituye por la hora del último guardado.

Un diseño de **Configuración predeterminada del sistema** no se puede modificar. Su cabecera muestra «This is a system default layout and cannot be edited.» y no tiene botón **Guardar**. [Clone](README.md) el diseño en la pestaña **Diseños** y edite la copia.

### La comprobación previa al guardado

Antes de almacenar un diseño, DocBits lo comprueba. Si algo está mal, un cuadro de diálogo enumera cada problema y, al seleccionar una entrada, se salta al elemento en el lienzo:

- el diseño **no tiene nombre** (todo diseño necesita uno: cámbiele el nombre con el lápiz situado junto al nombre),
- un **campo se utiliza dos veces** en el diseño,
- un **grupo está vacío**,
- un campo del diseño **ya no existe** en la [configuración de Campos](../fields/configuring-field-properties-1.md) del tipo de documento, por ejemplo porque se le cambió el nombre.

Para el último caso, el cuadro de diálogo ofrece **Remove missing fields** y **Remove missing fields (and save)**. Ambos eliminan del diseño los elementos afectados; después puede volver a colocar el campo con su nuevo nombre. Corrija los demás problemas en el lienzo y seleccione **Guardar** de nuevo. Los diseños con un nombre de campo utilizado dos veces también se rechazan con un mensaje que indica el campo.

### Salir con cambios sin guardar

Si intenta salir del Creador de diseño con cambios sin guardar, DocBits pregunta **¿Descartar cambios?**. Seleccione **Cancelar** para quedarse y guardar, u **OK** para salir sin guardar. La misma pregunta aparece cuando cambia el tipo de documento, el tipo de diseño o, en el creador basado en el origen, el origen. Si cierra la pestaña del navegador, es el propio navegador quien le avisa.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-es.png" alt="Cuadro de diálogo que pide confirmar la salida del Layout Builder con cambios sin guardar"><figcaption>Confirmación que se muestra al salir con cambios sin guardar.</figcaption></figure>

## Otras acciones de la cabecera

Las demás acciones del diseño son botones de icono independientes junto a **Guardar**; sitúe el cursor sobre un icono para ver su nombre:

- **Undo** y **Redo**: retroceden y avanzan por sus ediciones en el creador. **Ctrl+Z** deshace, **Ctrl+Shift+Z** (o **Ctrl+Y**) rehace; en un Mac utilice **Cmd** en lugar de **Ctrl**. Dentro de un campo de texto se aplica el deshacer propio del navegador.
- **Edit JSON** (en un diseño de solo lectura: **View JSON**): muestra o edita la definición en bruto del diseño como JSON. Utilícelo solo si conoce el formato del diseño.
- **Copy JSON**: copia la definición del diseño al portapapeles.
- **Configuración de diseño**: abre la configuración general del diseño, véase más abajo.
- **Autogenerar plantilla**: crea un diseño automáticamente a partir de los campos del tipo de documento. Solo disponible en los diseños de Validación de campos.
- **Apply Default layout to Origins** y **Use default template**: solo se muestran cuando **Manage Layouts** está desactivado para el tipo de documento (el creador basado en el origen, véase [Origin Layouts](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** copia el diseño predeterminado a los diseños de los orígenes que seleccione; **Use default template** restablece el diseño actual al predeterminado tras confirmarlo. Ambos sustituyen la disposición que ve, así que compruebe antes el tipo de documento y el diseño, o clone antes el diseño.

{% hint style="warning" %}
**Autogenerar plantilla** y **Use default template** sustituyen la disposición del creador. Compruebe el resultado antes de seleccionar **Guardar**.
{% endhint %}

### Configuración de diseño

**Configuración de diseño** abre un pequeño cuadro de diálogo con casillas para todo el diseño:

- **Show Tab Index**: muestra el número del índice de pestañas en los campos del creador, para que pueda comprobar el orden de tabulación. Es una ayuda de visualización para la edición.
- **Generar automáticamente el índice de pestañas**: los índices de pestañas se asignan automáticamente a los campos de entrada, en orden secuencial.
- **Disable Extraction**: oculta el cuadro gris de confirmación de la extracción en la pantalla de validación de campos.
- **Tiempo de validación gastado contador**: muestra un contador del tiempo empleado en la vista de validación.

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-es.png" alt="Cuadro de diálogo Configuración de diseño con cuatro casillas"><figcaption><p>El cuadro de diálogo <strong>Configuración de diseño</strong>.</p></figcaption></figure>

Recuerde seleccionar **Guardar** después de cambiar un ajuste.

## Aplicar los cambios

Un diseño no se copia en un documento. DocBits elige el diseño de un documento cada vez que se abre el documento, y de nuevo después de guardarlo, comprobando las [reglas de selección](layout-selection-rules.md) con los valores actuales del documento:

- Una vez guardado, el diseño actualizado lo utilizan todos los documentos que las reglas le asignan, tanto los nuevos como los ya procesados.
- Para cambiar el diseño que recibe un documento, cambie las reglas de selección, no el diseño.

## Probar los cambios

Después de guardar, abra un documento de ese tipo de documento y compruebe que los campos y los grupos aparecen como esperaba. Si falta algo, vuelva al Creador de diseño, ajuste el diseño y guarde de nuevo.
